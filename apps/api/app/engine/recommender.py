"""
Rule-Based Recommendation Engine (MVP)

Performs deterministic matching and ranking based on:
1. Category and pricing model matching (with graceful filter relaxation if combo is empty)
2. Direct tag overlap
3. Normalized keyword, multi-word, and whole-word synonym matching
4. Quality & popularity tie-breakers (rating, popularity_score, featured status)
5. Graceful fallback recommendations when strict keyword matches yield 0 hits
"""

from typing import List, Optional, Set, Tuple
from sqlalchemy.orm import Session, joinedload, selectinload
from app.engine.text_matching import (
    expand_token_synonyms,
    extract_words,
    normalize_compact,
    tokenize_query,
)
from app.models.category import Category
from app.models.tool import Tool
from app.schemas.recommendation import (
    RecommendationQuery,
    RecommendationResponse,
    RecommendedTool,
)


class RuleBasedRecommender:
    def recommend(self, db: Session, query: RecommendationQuery) -> RecommendationResponse:
        base_stmt = db.query(Tool).options(joinedload(Tool.category), selectinload(Tool.tags))
        applied_rules: List[str] = []

        stmt = base_stmt
        if query.category_id is not None:
            stmt = stmt.filter(Tool.category_id == query.category_id)
            applied_rules.append(f"category_id={query.category_id}")

        if query.category_slug:
            stmt = stmt.join(Tool.category).filter(Category.slug == query.category_slug)
            applied_rules.append(f"category_slug={query.category_slug}")

        if query.pricing_model:
            stmt = stmt.filter(Tool.pricing_model == query.pricing_model)
            applied_rules.append(f"pricing_model={query.pricing_model}")

        candidates = stmt.all()
        relaxed_note: Optional[str] = None

        # Relax strict category+pricing combo if no tools exist for that exact intersection
        if not candidates and (query.category_slug or query.category_id is not None) and query.pricing_model:
            relaxed_stmt = base_stmt
            if query.category_id is not None:
                relaxed_stmt = relaxed_stmt.filter(Tool.category_id == query.category_id)
            if query.category_slug:
                relaxed_stmt = relaxed_stmt.join(Tool.category).filter(
                    Category.slug == query.category_slug
                )
            candidates = relaxed_stmt.all()
            if candidates:
                applied_rules.append("relaxed_pricing_filter")
                relaxed_note = f"No exact '{query.pricing_model}' tools in category; showing category matches"

        if not candidates:
            candidates = base_stmt.all()
            if query.category_slug or query.category_id is not None or query.pricing_model:
                applied_rules.append("relaxed_all_filters")
                relaxed_note = "Expanded across full catalog"

        requested_tags = {t.strip().lower() for t in (query.tags or []) if t.strip()}
        compact_query = normalize_compact(query.query or "")
        query_tokens = tokenize_query(query.query)

        if requested_tags:
            applied_rules.append("tag_overlap")
        if query_tokens or compact_query:
            applied_rules.append("keyword_and_synonym_matching")
        applied_rules.append("rating_and_popularity_ranking")

        scored: List[Tuple[float, Tool, List[str]]] = []
        require_relevance = bool(requested_tags or query_tokens or compact_query)

        for tool in candidates:
            relevance_score, reasons = self._score_relevance(
                tool, requested_tags, compact_query, query_tokens
            )
            if require_relevance and relevance_score == 0.0:
                continue

            if relaxed_note:
                reasons.append(relaxed_note)
            quality_score = self._score_quality(tool, reasons)
            total_score = round(relevance_score + quality_score, 2)
            scored.append((total_score, tool, reasons))

        # Graceful fallback: if filters + keywords produced 0 exact/synonym hits,
        # rank top candidates from the candidate pool so the recommender is always helpful.
        if not scored and candidates:
            applied_rules.append("popular_fallback")
            for tool in candidates:
                reasons = [relaxed_note or "Top-rated match in selected scope"]
                quality_score = self._score_quality(tool, reasons)
                scored.append((round(quality_score, 2), tool, reasons))

        scored.sort(
            key=lambda item: (
                item[0],
                item[1].rating,
                item[1].popularity_score,
                item[1].is_featured,
            ),
            reverse=True,
        )

        top = scored[: query.limit]
        results = [
            RecommendedTool(tool=tool, score=score, reasons=reasons)
            for score, tool, reasons in top
        ]
        return RecommendationResponse(
            results=results,
            total=len(results),
            applied_rules=applied_rules,
        )

    def recommend_similar(
        self, db: Session, tool_id: int, limit: int = 5
    ) -> Optional[RecommendationResponse]:
        target = (
            db.query(Tool)
            .options(joinedload(Tool.category), selectinload(Tool.tags))
            .filter(Tool.id == tool_id)
            .first()
        )
        if not target:
            return None

        target_tag_slugs = {tag.slug for tag in target.tags}
        others = (
            db.query(Tool)
            .options(joinedload(Tool.category), selectinload(Tool.tags))
            .filter(Tool.id != tool_id)
            .all()
        )

        scored: List[Tuple[float, Tool, List[str]]] = []
        for candidate in others:
            score = 0.0
            reasons: List[str] = []

            if candidate.category_id == target.category_id:
                score += 30.0
                if candidate.category:
                    reasons.append(f"Same category: {candidate.category.name}")

            shared_tags = [tag.name for tag in candidate.tags if tag.slug in target_tag_slugs]
            if shared_tags:
                score += 20.0 * len(shared_tags)
                reasons.append(f"Shared tags: {', '.join(shared_tags)}")

            if candidate.pricing_model == target.pricing_model:
                score += 10.0
                reasons.append(f"Same pricing: {candidate.pricing_model}")

            if score == 0.0:
                continue

            score += self._score_quality(candidate, reasons)
            scored.append((round(score, 2), candidate, reasons))

        scored.sort(
            key=lambda item: (item[0], item[1].rating, item[1].popularity_score),
            reverse=True,
        )
        top = scored[:limit]
        results = [
            RecommendedTool(tool=tool, score=score, reasons=reasons)
            for score, tool, reasons in top
        ]
        return RecommendationResponse(
            results=results,
            total=len(results),
            applied_rules=["same_category", "shared_tags", "same_pricing", "quality_ranking"],
        )

    @staticmethod
    def _score_relevance(
        tool: Tool,
        requested_tags: Set[str],
        compact_query: str,
        query_tokens: List[str],
    ) -> Tuple[float, List[str]]:
        score = 0.0
        reasons: List[str] = []

        tool_tag_names = {tag.name.lower() for tag in tool.tags}
        tool_tag_slugs = {tag.slug.lower() for tag in tool.tags}
        matched_tags = [
            tag.name
            for tag in tool.tags
            if tag.name.lower() in requested_tags or tag.slug.lower() in requested_tags
        ]
        if matched_tags:
            score += 25.0 * len(matched_tags)
            reasons.append(f"Matches tags: {', '.join(matched_tags)}")

        name_lower = tool.name.lower()
        desc_lower = tool.description.lower()
        cat_lower = tool.category.name.lower() if tool.category else ""
        tag_text = " ".join(tool_tag_names | tool_tag_slugs)

        name_words = extract_words(tool.name)
        tag_cat_words = extract_words(f"{cat_lower} {tag_text}")
        desc_words = extract_words(tool.description)
        all_words = name_words | tag_cat_words | desc_words

        compact_name = normalize_compact(tool.name)
        compact_all = normalize_compact(f"{tool.name} {tool.slug} {cat_lower} {tag_text}")

        if compact_query and compact_query in compact_name:
            score += 45.0
            reasons.append(f"Direct name match: {tool.name}")
        elif compact_query and compact_query in compact_all:
            score += 25.0
            reasons.append("Direct tag/category match")

        if query_tokens:
            matched_keywords: List[str] = []
            matched_synonyms: List[str] = []

            for token in query_tokens:
                token_hit = False
                if token in name_words or (len(token) >= 4 and token in name_lower):
                    score += 20.0
                    token_hit = True
                if token in tag_cat_words or (len(token) >= 4 and (token in cat_lower or token in tag_text)):
                    score += 15.0
                    token_hit = True
                if token in desc_words or (len(token) >= 4 and token in desc_lower):
                    score += 10.0
                    token_hit = True

                if token_hit:
                    matched_keywords.append(token)
                else:
                    synonyms = expand_token_synonyms(token)
                    if synonyms & all_words:
                        score += 8.0
                        matched_synonyms.append(token)

            if matched_keywords:
                reasons.append(f"Matches keywords: {', '.join(matched_keywords)}")
            if matched_synonyms:
                reasons.append(f"Related concepts: {', '.join(matched_synonyms)}")

        return score, reasons

    @staticmethod
    def _score_quality(tool: Tool, reasons: List[str]) -> float:
        quality = (tool.rating * 5.0) + (min(tool.popularity_score, 100) * 0.1)
        if tool.is_featured:
            quality += 5.0
            reasons.append("Featured pick")
        elif tool.rating >= 4.5:
            reasons.append(f"High rating ({tool.rating:.1f}/5)")
        return quality


recommender = RuleBasedRecommender()
