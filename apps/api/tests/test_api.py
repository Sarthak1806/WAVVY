def test_health_check(client):
    response = client.get("/api/v1/health/")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "wavyy-api",
        "database": "connected",
    }


def test_list_categories_and_tags(client):
    cat_resp = client.get("/api/v1/categories/")
    assert cat_resp.status_code == 200
    categories = cat_resp.json()
    assert len(categories) >= 6

    tag_resp = client.get("/api/v1/tags/")
    assert tag_resp.status_code == 200
    assert len(tag_resp.json()) > 0


def test_list_tools_with_filters(client):
    resp = client.get("/api/v1/tools/", params={"pricing_model": "open_source"})
    assert resp.status_code == 200
    tools = resp.json()
    assert len(tools) >= 1
    assert all(tool["pricing_model"] == "open_source" for tool in tools)

    search_resp = client.get("/api/v1/tools/", params={"q": "Cursor"})
    assert search_resp.status_code == 200
    assert any(tool["slug"] == "cursor" for tool in search_resp.json())

    antigravity_resp = client.get("/api/v1/tools/", params={"q": "anti-gravity"})
    assert antigravity_resp.status_code == 200
    assert any(tool["slug"] == "antigravity" for tool in antigravity_resp.json())

    chatgpt_resp = client.get("/api/v1/tools/", params={"q": "chat gpt"})
    assert chatgpt_resp.status_code == 200
    assert any(tool["slug"] == "chatgpt" for tool in chatgpt_resp.json())


def test_create_category_and_tool_rollback(client):
    cat_resp = client.post(
        "/api/v1/categories/",
        json={"name": "Test Category", "slug": "test-category", "description": "Temp"},
    )
    assert cat_resp.status_code == 201
    category_id = cat_resp.json()["id"]

    tool_resp = client.post(
        "/api/v1/tools/",
        json={
            "name": "Temp AI Tool",
            "slug": "temp-ai-tool",
            "description": "Temporary test tool for API validation.",
            "website_url": "https://example.com/temp-ai",
            "pricing_model": "free",
            "rating": 4.9,
            "popularity_score": 50,
            "is_featured": False,
            "category_id": category_id,
            "tags": ["testing", "coding"],
        },
    )
    assert tool_resp.status_code == 201
    created = tool_resp.json()
    assert created["slug"] == "temp-ai-tool"
    assert len(created["tags"]) == 2

    dup_resp = client.post(
        "/api/v1/tools/",
        json={
            "name": "Temp AI Tool",
            "slug": "temp-ai-tool",
            "description": "Duplicate slug test.",
            "website_url": "https://example.com/temp-ai",
            "pricing_model": "free",
            "category_id": category_id,
        },
    )
    assert dup_resp.status_code == 409


def test_rule_based_recommendations(client):
    resp = client.post(
        "/api/v1/recommend/",
        json={
            "query": "ide autocomplete",
            "category_slug": "code-developer-tools",
            "tags": ["coding"],
            "limit": 5,
        },
    )
    assert resp.status_code == 200
    payload = resp.json()
    assert payload["total"] >= 1
    assert "tag_overlap" in payload["applied_rules"]
    assert "keyword_and_synonym_matching" in payload["applied_rules"]

    top_result = payload["results"][0]
    assert top_result["score"] > 0
    assert len(top_result["reasons"]) >= 1
    assert top_result["tool"]["slug"] in {"cursor", "github-copilot", "windsurf", "continue"}


def test_natural_language_agent_and_fallback_recommendations(client):
    agent_resp = client.post(
        "/api/v1/recommend/",
        json={"query": "I need an autonomous coding agent like anti-gravity", "limit": 5},
    )
    assert agent_resp.status_code == 200
    agent_slugs = [item["tool"]["slug"] for item in agent_resp.json()["results"]]
    assert "antigravity" in agent_slugs

    image_resp = client.post(
        "/api/v1/recommend/",
        json={"query": "image creation", "limit": 4},
    )
    assert image_resp.status_code == 200
    image_slugs = [item["tool"]["slug"] for item in image_resp.json()["results"]]
    assert image_slugs[0] == "midjourney"
    assert "figma-ai" in image_slugs

    relaxed_resp = client.post(
        "/api/v1/recommend/",
        json={"category_slug": "image-design", "pricing_model": "free", "limit": 4},
    )
    assert relaxed_resp.status_code == 200
    relaxed_payload = relaxed_resp.json()
    assert relaxed_payload["total"] >= 1
    assert "relaxed_pricing_filter" in relaxed_payload["applied_rules"]

    fallback_resp = client.post(
        "/api/v1/recommend/",
        json={"query": "zzzznonexistentterm", "limit": 3},
    )
    assert fallback_resp.status_code == 200
    fallback_payload = fallback_resp.json()
    assert fallback_payload["total"] == 3
    assert "popular_fallback" in fallback_payload["applied_rules"]


def test_similar_tools_recommendation(client):
    tools_resp = client.get("/api/v1/tools/", params={"q": "Cursor"})
    cursor_id = next(t["id"] for t in tools_resp.json() if t["slug"] == "cursor")

    similar_resp = client.get(f"/api/v1/recommend/similar/{cursor_id}", params={"limit": 3})
    assert similar_resp.status_code == 200
    payload = similar_resp.json()
    assert payload["total"] >= 1
    assert all(item["tool"]["id"] != cursor_id for item in payload["results"])
