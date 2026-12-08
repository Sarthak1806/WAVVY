import re
from typing import List, Optional
from sqlalchemy import or_
from sqlalchemy.orm import Session, joinedload, selectinload
from app.engine.text_matching import (
    expand_token_synonyms,
    extract_words,
    normalize_compact,
    tokenize_query,
)
from app.models.category import Category
from app.models.tag import Tag
from app.models.tool import Tool
from app.schemas.tool import ToolCreate


def slugify_tag(value: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    return cleaned or "tag"


def get_or_create_tags(db: Session, tag_names: List[str]) -> List[Tag]:
    tags: List[Tag] = []
    seen_slugs: set[str] = set()
    for raw_name in tag_names:
        name = raw_name.strip()
        if not name:
            continue
        slug = slugify_tag(name)
        if slug in seen_slugs:
            continue
        seen_slugs.add(slug)

        tag = db.query(Tag).filter(or_(Tag.slug == slug, Tag.name.ilike(name))).first()
        if not tag:
            tag = Tag(name=name, slug=slug)
            db.add(tag)
            db.flush()
        tags.append(tag)
    return tags


def get_tool(db: Session, tool_id: int) -> Optional[Tool]:
    return (
        db.query(Tool)
        .options(joinedload(Tool.category), selectinload(Tool.tags))
        .filter(Tool.id == tool_id)
        .first()
    )


def get_tool_by_slug(db: Session, slug: str) -> Optional[Tool]:
    return (
        db.query(Tool)
        .options(joinedload(Tool.category), selectinload(Tool.tags))
        .filter(Tool.slug == slug)
        .first()
    )


def _score_tool_search(tool: Tool, compact_query: str, tokens: List[str]) -> int:
    name_lower = tool.name.lower()
    desc_lower = tool.description.lower()
    cat_lower = tool.category.name.lower() if tool.category else ""
    tag_text = " ".join(f"{t.name} {t.slug}" for t in tool.tags).lower()
    all_words = extract_words(f"{tool.name} {cat_lower} {tag_text} {tool.description}")
    compact_haystack = normalize_compact(
        f"{tool.name} {tool.slug} {cat_lower} {tag_text} {tool.description}"
    )

    score = 0
    if compact_query and compact_query in normalize_compact(tool.name):
        score += 100
    elif compact_query and compact_query in compact_haystack:
        score += 60

    for tok in tokens:
        if tok in name_lower:
            score += 30
        elif tok in tag_text or tok in cat_lower:
            score += 20
        elif tok in desc_lower:
            score += 12
        else:
            synonyms = expand_token_synonyms(tok)
            if synonyms & all_words:
                score += 6
    return score


def get_tools(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    q: Optional[str] = None,
    category_id: Optional[int] = None,
    category_slug: Optional[str] = None,
    pricing_model: Optional[str] = None,
    tag: Optional[str] = None,
) -> List[Tool]:
    stmt = db.query(Tool).options(joinedload(Tool.category), selectinload(Tool.tags))

    if category_id is not None:
        stmt = stmt.filter(Tool.category_id == category_id)

    if category_slug:
        stmt = stmt.join(Tool.category).filter(Category.slug == category_slug)

    if pricing_model:
        stmt = stmt.filter(Tool.pricing_model == pricing_model)

    if tag:
        normalized_tag = slugify_tag(tag)
        stmt = stmt.filter(
            Tool.tags.any(or_(Tag.slug == normalized_tag, Tag.name.ilike(tag.strip())))
        )

    if q and q.strip():
        candidates = stmt.all()
        compact_query = normalize_compact(q)
        tokens = tokenize_query(q)
        scored = [
            (_score_tool_search(tool, compact_query, tokens), tool)
            for tool in candidates
        ]
        matched = [item for item in scored if item[0] > 0]
        matched.sort(
            key=lambda item: (
                item[0],
                item[1].is_featured,
                item[1].popularity_score,
                item[1].rating,
            ),
            reverse=True,
        )
        return [tool for _, tool in matched[skip : skip + limit]]

    return (
        stmt.order_by(
            Tool.is_featured.desc(),
            Tool.popularity_score.desc(),
            Tool.rating.desc(),
            Tool.id.asc(),
        )
        .offset(skip)
        .limit(limit)
        .all()
    )


def create_tool(db: Session, tool: ToolCreate) -> Tool:
    payload = tool.model_dump(exclude={"tags"})
    payload["website_url"] = str(tool.website_url)

    db_tool = Tool(**payload)
    if tool.tags:
        db_tool.tags = get_or_create_tags(db, tool.tags)

    db.add(db_tool)
    db.commit()
    return get_tool(db, db_tool.id)  # type: ignore[return-value]
