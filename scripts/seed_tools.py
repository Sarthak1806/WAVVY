"""
WAVYY Initial Tools Catalog Seeder (MVP)

Idempotently populates AI categories, tags, and curated AI tools & agents
into the PostgreSQL database.
"""

from pathlib import Path
import sys

API_DIR = Path(__file__).resolve().parents[1] / "apps" / "api"
if str(API_DIR) not in sys.path:
    sys.path.insert(0, str(API_DIR))

from app.core.database import SessionLocal  # noqa: E402
from app.crud import crud_category, crud_tool  # noqa: E402
from app.schemas.category import CategoryCreate  # noqa: E402
from app.schemas.tool import ToolCreate  # noqa: E402

CATEGORIES = [
    {
        "name": "AI Agents & App Builders",
        "slug": "ai-agents-app-builders",
        "description": "Autonomous coding agents, multi-agent frameworks, and full-stack AI app builders.",
    },
    {
        "name": "General Assistants & Chatbots",
        "slug": "general-assistants-chatbots",
        "description": "General-purpose conversational AI assistants for reasoning, writing, coding, and daily tasks.",
    },
    {
        "name": "Code & Developer Tools",
        "slug": "code-developer-tools",
        "description": "AI coding assistants, IDE copilots, code review, and debugging tools.",
    },
    {
        "name": "Writing & Content",
        "slug": "writing-content",
        "description": "Copywriting, long-form drafting, editing, and grammar assistants.",
    },
    {
        "name": "Image & Design",
        "slug": "image-design",
        "description": "Text-to-image generators, UI design helpers, and photo editors.",
    },
    {
        "name": "Research & Knowledge",
        "slug": "research-knowledge",
        "description": "AI search engines, paper summarizers, and citation assistants.",
    },
    {
        "name": "Productivity & Automation",
        "slug": "productivity-automation",
        "description": "Meeting notes, workflow automation, and task management copilots.",
    },
    {
        "name": "Audio & Video",
        "slug": "audio-video",
        "description": "Voice synthesis, music generation, transcription, and AI video creation.",
    },
]

TOOLS = [
    {
        "name": "ChatGPT",
        "slug": "chatgpt",
        "description": "OpenAI conversational assistant and agent platform for reasoning, coding, writing, deep research, image generation, and custom GPTs.",
        "website_url": "https://chatgpt.com",
        "pricing_model": "freemium",
        "rating": 4.9,
        "popularity_score": 100,
        "is_featured": True,
        "category_slug": "general-assistants-chatbots",
        "tags": ["chatbot", "gpt", "assistant", "coding", "writing", "research", "agents"],
    },
    {
        "name": "Antigravity",
        "slug": "antigravity",
        "description": "Google Antigravity agentic AI IDE and autonomous coding agent for planning, multi-file software engineering, terminal execution, and browser verification.",
        "website_url": "https://antigravity.google",
        "pricing_model": "free",
        "rating": 4.9,
        "popularity_score": 97,
        "is_featured": True,
        "category_slug": "ai-agents-app-builders",
        "tags": ["agent", "agentic", "autonomous", "ide", "coding", "anti-gravity", "workflows"],
    },
    {
        "name": "Claude",
        "slug": "claude",
        "description": "Anthropic AI assistant known for long-context analysis, nuanced writing, software engineering, and Claude Code agent workflows.",
        "website_url": "https://claude.ai",
        "pricing_model": "freemium",
        "rating": 4.9,
        "popularity_score": 98,
        "is_featured": True,
        "category_slug": "general-assistants-chatbots",
        "tags": ["chatbot", "assistant", "coding", "writing", "analysis", "agents"],
    },
    {
        "name": "Google Gemini",
        "slug": "google-gemini",
        "description": "Google multimodal AI assistant integrated across search, Workspace, coding, and deep research workflows.",
        "website_url": "https://gemini.google.com",
        "pricing_model": "freemium",
        "rating": 4.8,
        "popularity_score": 97,
        "is_featured": True,
        "category_slug": "general-assistants-chatbots",
        "tags": ["chatbot", "assistant", "multimodal", "research", "coding", "google"],
    },
    {
        "name": "Microsoft Copilot",
        "slug": "microsoft-copilot",
        "description": "Everyday AI companion integrated into Windows, Edge, and Microsoft 365 for chat, search, and document drafting.",
        "website_url": "https://copilot.microsoft.com",
        "pricing_model": "freemium",
        "rating": 4.5,
        "popularity_score": 88,
        "is_featured": False,
        "category_slug": "general-assistants-chatbots",
        "tags": ["chatbot", "assistant", "productivity", "search", "office"],
    },
    {
        "name": "Grok",
        "slug": "grok",
        "description": "Conversational AI assistant with real-time web context, reasoning modes, and image generation.",
        "website_url": "https://grok.com",
        "pricing_model": "freemium",
        "rating": 4.5,
        "popularity_score": 86,
        "is_featured": False,
        "category_slug": "general-assistants-chatbots",
        "tags": ["chatbot", "assistant", "search", "realtime"],
    },
    {
        "name": "Devin",
        "slug": "devin",
        "description": "Autonomous AI software engineer agent capable of planning tasks, writing code, running tests, and opening pull requests.",
        "website_url": "https://devin.ai",
        "pricing_model": "paid",
        "rating": 4.6,
        "popularity_score": 90,
        "is_featured": True,
        "category_slug": "ai-agents-app-builders",
        "tags": ["agent", "autonomous", "coding", "software-engineering", "debugging"],
    },
    {
        "name": "Manus",
        "slug": "manus",
        "description": "General autonomous AI agent for multi-step web research, data analysis, report generation, and task execution.",
        "website_url": "https://manus.im",
        "pricing_model": "freemium",
        "rating": 4.6,
        "popularity_score": 89,
        "is_featured": True,
        "category_slug": "ai-agents-app-builders",
        "tags": ["agent", "autonomous", "research", "automation", "workflows"],
    },
    {
        "name": "Bolt.new",
        "slug": "bolt-new",
        "description": "Browser-based AI full-stack app builder agent that scaffolds, edits, runs, and deploys web applications from prompts.",
        "website_url": "https://bolt.new",
        "pricing_model": "freemium",
        "rating": 4.7,
        "popularity_score": 92,
        "is_featured": True,
        "category_slug": "ai-agents-app-builders",
        "tags": ["app-builder", "agent", "fullstack", "web", "prototyping"],
    },
    {
        "name": "Lovable",
        "slug": "lovable",
        "description": "AI full-stack software builder turning natural language prompts into React and database-backed web apps.",
        "website_url": "https://lovable.dev",
        "pricing_model": "freemium",
        "rating": 4.7,
        "popularity_score": 91,
        "is_featured": True,
        "category_slug": "ai-agents-app-builders",
        "tags": ["app-builder", "agent", "fullstack", "no-code", "prototyping"],
    },
    {
        "name": "v0 by Vercel",
        "slug": "v0-vercel",
        "description": "Generative UI and frontend agent that creates React, Tailwind CSS, and Next.js components from text or mockups.",
        "website_url": "https://v0.dev",
        "pricing_model": "freemium",
        "rating": 4.7,
        "popularity_score": 90,
        "is_featured": False,
        "category_slug": "ai-agents-app-builders",
        "tags": ["ui", "frontend", "react", "app-builder", "prototyping"],
    },
    {
        "name": "CrewAI",
        "slug": "crewai",
        "description": "Open-source Python framework for orchestrating collaborative role-playing autonomous AI agents.",
        "website_url": "https://www.crewai.com",
        "pricing_model": "open_source",
        "rating": 4.7,
        "popularity_score": 89,
        "is_featured": True,
        "category_slug": "ai-agents-app-builders",
        "tags": ["agent", "multi-agent", "python", "automation", "workflows", "open-source"],
    },
    {
        "name": "LangGraph",
        "slug": "langgraph",
        "description": "Stateful multi-actor agent orchestration framework for building reliable, controllable LLM workflows.",
        "website_url": "https://www.langchain.com/langgraph",
        "pricing_model": "open_source",
        "rating": 4.7,
        "popularity_score": 88,
        "is_featured": False,
        "category_slug": "ai-agents-app-builders",
        "tags": ["agent", "multi-agent", "python", "llm", "workflows", "open-source"],
    },
    {
        "name": "Cline",
        "slug": "cline",
        "description": "Open-source autonomous coding agent inside VS Code that edits files, runs terminal commands, and uses browser tools.",
        "website_url": "https://cline.bot",
        "pricing_model": "open_source",
        "rating": 4.8,
        "popularity_score": 90,
        "is_featured": False,
        "category_slug": "ai-agents-app-builders",
        "tags": ["agent", "autonomous", "ide", "vscode", "coding", "open-source"],
    },
    {
        "name": "Aider",
        "slug": "aider",
        "description": "Open-source terminal AI pair programming agent that edits multi-file codebases and creates clean Git commits.",
        "website_url": "https://aider.chat",
        "pricing_model": "open_source",
        "rating": 4.8,
        "popularity_score": 87,
        "is_featured": False,
        "category_slug": "ai-agents-app-builders",
        "tags": ["agent", "cli", "coding", "git", "open-source"],
    },
    {
        "name": "Cursor",
        "slug": "cursor",
        "description": "AI-first code editor built for pair programming, multi-file refactoring, agentic edits, and codebase chat.",
        "website_url": "https://www.cursor.com",
        "pricing_model": "freemium",
        "rating": 4.8,
        "popularity_score": 96,
        "is_featured": True,
        "category_slug": "code-developer-tools",
        "tags": ["ide", "coding", "autocomplete", "refactoring", "agent"],
    },
    {
        "name": "Windsurf",
        "slug": "windsurf",
        "description": "Agentic AI IDE featuring Cascade flow for deep codebase understanding, multi-file edits, and inline completions.",
        "website_url": "https://windsurf.com",
        "pricing_model": "freemium",
        "rating": 4.7,
        "popularity_score": 91,
        "is_featured": False,
        "category_slug": "code-developer-tools",
        "tags": ["ide", "agentic", "coding", "autocomplete"],
    },
    {
        "name": "GitHub Copilot",
        "slug": "github-copilot",
        "description": "Inline code completion, coding agent, chat, and pull request assistance integrated into major IDEs.",
        "website_url": "https://github.com/features/copilot",
        "pricing_model": "paid",
        "rating": 4.6,
        "popularity_score": 95,
        "is_featured": True,
        "category_slug": "code-developer-tools",
        "tags": ["ide", "coding", "autocomplete", "github", "agent"],
    },
    {
        "name": "Continue",
        "slug": "continue",
        "description": "Open-source IDE extension for connecting custom LLMs to VS Code and JetBrains.",
        "website_url": "https://www.continue.dev",
        "pricing_model": "open_source",
        "rating": 4.5,
        "popularity_score": 80,
        "is_featured": False,
        "category_slug": "code-developer-tools",
        "tags": ["ide", "coding", "open-source", "local-llm"],
    },
    {
        "name": "Perplexity",
        "slug": "perplexity",
        "description": "Conversational AI answer engine providing real-time web search with inline citations.",
        "website_url": "https://www.perplexity.ai",
        "pricing_model": "freemium",
        "rating": 4.8,
        "popularity_score": 94,
        "is_featured": True,
        "category_slug": "research-knowledge",
        "tags": ["search", "citations", "research", "web"],
    },
    {
        "name": "NotebookLM",
        "slug": "notebooklm",
        "description": "Source-grounded research assistant for synthesizing PDFs, notes, and documents with audio overviews.",
        "website_url": "https://notebooklm.google.com",
        "pricing_model": "free",
        "rating": 4.7,
        "popularity_score": 89,
        "is_featured": True,
        "category_slug": "research-knowledge",
        "tags": ["research", "pdf", "summarization", "notes"],
    },
    {
        "name": "Elicit",
        "slug": "elicit",
        "description": "AI research assistant built to automate literature reviews and extract findings from academic papers.",
        "website_url": "https://elicit.com",
        "pricing_model": "freemium",
        "rating": 4.5,
        "popularity_score": 76,
        "is_featured": False,
        "category_slug": "research-knowledge",
        "tags": ["academic", "papers", "research", "citations"],
    },
    {
        "name": "Notion AI",
        "slug": "notion-ai",
        "description": "Workspace assistant for summarizing docs, drafting notes, and answering questions across Notion.",
        "website_url": "https://www.notion.so/product/ai",
        "pricing_model": "paid",
        "rating": 4.5,
        "popularity_score": 87,
        "is_featured": False,
        "category_slug": "productivity-automation",
        "tags": ["notes", "docs", "workspace", "summarization"],
    },
    {
        "name": "n8n",
        "slug": "n8n",
        "description": "Workflow automation platform with native AI agent nodes, webhooks, and self-hosting support.",
        "website_url": "https://n8n.io",
        "pricing_model": "open_source",
        "rating": 4.7,
        "popularity_score": 88,
        "is_featured": True,
        "category_slug": "productivity-automation",
        "tags": ["automation", "workflows", "agent", "open-source", "api"],
    },
    {
        "name": "Zapier AI",
        "slug": "zapier-ai",
        "description": "No-code AI automation and agent platform connecting thousands of SaaS apps with automated workflows.",
        "website_url": "https://zapier.com/ai",
        "pricing_model": "freemium",
        "rating": 4.6,
        "popularity_score": 89,
        "is_featured": False,
        "category_slug": "productivity-automation",
        "tags": ["automation", "agent", "workflows", "integrations", "no-code"],
    },
    {
        "name": "Grammarly",
        "slug": "grammarly",
        "description": "Writing assistant for grammar correction, tone adjustments, and clarity rewrites.",
        "website_url": "https://www.grammarly.com",
        "pricing_model": "freemium",
        "rating": 4.6,
        "popularity_score": 91,
        "is_featured": False,
        "category_slug": "writing-content",
        "tags": ["writing", "grammar", "editing", "copywriting"],
    },
    {
        "name": "Jasper",
        "slug": "jasper",
        "description": "AI marketing and copywriting platform for blogs, campaigns, and brand-consistent content creation.",
        "website_url": "https://www.jasper.ai",
        "pricing_model": "paid",
        "rating": 4.4,
        "popularity_score": 82,
        "is_featured": False,
        "category_slug": "writing-content",
        "tags": ["writing", "blog", "copywriting", "marketing"],
    },
    {
        "name": "Midjourney",
        "slug": "midjourney",
        "description": "High-fidelity AI image generation platform for concept art, illustrations, and visual design.",
        "website_url": "https://www.midjourney.com",
        "pricing_model": "paid",
        "rating": 4.8,
        "popularity_score": 93,
        "is_featured": True,
        "category_slug": "image-design",
        "tags": ["image-generation", "design", "art"],
    },
    {
        "name": "Figma AI",
        "slug": "figma-ai",
        "description": "UI/UX design assistant inside Figma for generating layouts, copy, and prototype interactions.",
        "website_url": "https://www.figma.com",
        "pricing_model": "freemium",
        "rating": 4.5,
        "popularity_score": 84,
        "is_featured": False,
        "category_slug": "image-design",
        "tags": ["ui-ux", "design", "prototyping"],
    },
    {
        "name": "ElevenLabs",
        "slug": "elevenlabs",
        "description": "Realistic AI text-to-speech, voice cloning, and dubbing studio for creators and developers.",
        "website_url": "https://elevenlabs.io",
        "pricing_model": "freemium",
        "rating": 4.7,
        "popularity_score": 90,
        "is_featured": True,
        "category_slug": "audio-video",
        "tags": ["audio", "tts", "voice", "api"],
    },
    {
        "name": "Runway",
        "slug": "runway",
        "description": "AI video generation and creative editing suite for text-to-video, motion control, and visual effects.",
        "website_url": "https://runwayml.com",
        "pricing_model": "freemium",
        "rating": 4.7,
        "popularity_score": 90,
        "is_featured": True,
        "category_slug": "audio-video",
        "tags": ["video", "video-generation", "editing", "creative"],
    },
    {
        "name": "Suno",
        "slug": "suno",
        "description": "AI music and song generation platform creating full tracks with vocals and instrumentals from prompts.",
        "website_url": "https://suno.com",
        "pricing_model": "freemium",
        "rating": 4.7,
        "popularity_score": 89,
        "is_featured": False,
        "category_slug": "audio-video",
        "tags": ["music", "audio", "song-generation", "creative"],
    },
    {
        "name": "Whisper",
        "slug": "openai-whisper",
        "description": "Open-source automatic speech recognition model for accurate multilingual transcription.",
        "website_url": "https://github.com/openai/whisper",
        "pricing_model": "open_source",
        "rating": 4.7,
        "popularity_score": 86,
        "is_featured": False,
        "category_slug": "audio-video",
        "tags": ["transcription", "audio", "open-source", "speech-to-text"],
    },
]


def seed_database() -> None:
    db = SessionLocal()
    try:
        category_map: dict[str, int] = {}
        created_categories = 0
        created_tools = 0

        for cat_data in CATEGORIES:
            existing_cat = crud_category.get_category_by_slug(db, slug=cat_data["slug"])
            if existing_cat:
                category_map[cat_data["slug"]] = existing_cat.id
            else:
                created_cat = crud_category.create_category(db, CategoryCreate(**cat_data))
                category_map[cat_data["slug"]] = created_cat.id
                created_categories += 1

        for tool_data in TOOLS:
            if crud_tool.get_tool_by_slug(db, slug=tool_data["slug"]):
                continue
            payload = {k: v for k, v in tool_data.items() if k != "category_slug"}
            payload["category_id"] = category_map[tool_data["category_slug"]]
            crud_tool.create_tool(db, ToolCreate(**payload))
            created_tools += 1

        print(
            f"Seed complete: {created_categories} categories created, "
            f"{created_tools} tools created."
        )
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
