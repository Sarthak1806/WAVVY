"""
Deterministic text normalization, tokenization, and synonym rules
shared by catalog search and the rule-based recommendation engine.
"""

import re
from typing import List, Set

STOPWORDS: Set[str] = {
    "a", "an", "and", "are", "as", "at", "be", "best", "build", "by",
    "can", "create", "creation", "do", "find", "for", "from", "generate",
    "generation", "generator", "get", "help", "how", "i", "in", "is", "it",
    "like", "looking", "make", "maker", "me", "my", "need", "of", "on", "or",
    "some", "suggest", "that", "the", "to", "tool", "tools", "use", "want",
    "what", "which", "with",
}

SYNONYM_GROUPS: List[Set[str]] = [
    {"agent", "agents", "agentic", "autonomous", "assistant", "copilot", "workflow", "workflows"},
    {"code", "coding", "developer", "dev", "programming", "ide", "software", "refactor", "refactoring"},
    {"chat", "chatbot", "chatgpt", "llm", "conversational", "gpt", "prompt"},
    {"write", "writing", "blog", "article", "copywriting", "content", "grammar", "text"},
    {"image", "images", "photo", "art", "design", "ui", "ux", "illustration", "graphic", "visual"},
    {"video", "videos", "animation", "clip", "editing", "film"},
    {"audio", "voice", "speech", "tts", "music", "song", "podcast", "transcription"},
    {"research", "search", "paper", "papers", "academic", "citation", "citations", "pdf"},
    {"automation", "automate", "workflows", "integration", "integrations", "no-code"},
    {"app", "apps", "website", "web", "frontend", "fullstack", "prototype", "prototyping"},
]

SYNONYM_MAP: dict[str, Set[str]] = {}
for group in SYNONYM_GROUPS:
    for word in group:
        SYNONYM_MAP[word] = group - {word}


def normalize_compact(text: str) -> str:
    """Lowercase and strip separators so 'anti-gravity' / 'anti gravity' -> 'antigravity'."""
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def extract_words(text: str | None) -> Set[str]:
    """Extract whole alphanumeric word tokens for exact word-boundary matching."""
    if not text:
        return set()
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def tokenize_query(text: str | None) -> List[str]:
    """Extract meaningful search tokens from a user query."""
    if not text:
        return []
    raw_tokens = re.findall(r"[a-z0-9]+", text.lower())
    meaningful = [tok for tok in raw_tokens if len(tok) >= 2 and tok not in STOPWORDS]
    if not meaningful:
        meaningful = [tok for tok in raw_tokens if len(tok) >= 2]
    seen: Set[str] = set()
    result: List[str] = []
    for tok in meaningful:
        if tok not in seen:
            seen.add(tok)
            result.append(tok)
    return result


def expand_token_synonyms(token: str) -> Set[str]:
    """Return deterministic synonym/stem variations for a token."""
    variants = {token}
    if token.endswith("s") and len(token) > 3:
        variants.add(token[:-1])
    if token.endswith("ing") and len(token) > 5:
        variants.add(token[:-3])
    if token in SYNONYM_MAP:
        variants.update(SYNONYM_MAP[token])
    return variants
