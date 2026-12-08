import {
  Category,
  RecommendationQuery,
  RecommendationResponse,
  Tag,
  Tool,
  ToolFilterParams,
} from '../types';

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? '/api/v1';

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...(init?.headers ?? {}),
    },
    ...init,
  });

  if (!response.ok) {
    const text = await response.text().catch(() => '');
    throw new Error(text || `Request failed with status ${response.status}`);
  }

  return response.json() as Promise<T>;
}

export function fetchCategories(): Promise<Category[]> {
  return request<Category[]>('/categories/');
}

export function fetchTags(): Promise<Tag[]> {
  return request<Tag[]>('/tags/');
}

export function fetchTools(params: ToolFilterParams = {}): Promise<Tool[]> {
  const searchParams = new URLSearchParams();
  if (params.q?.trim()) searchParams.set('q', params.q.trim());
  if (params.category_slug) searchParams.set('category_slug', params.category_slug);
  if (params.pricing_model) searchParams.set('pricing_model', params.pricing_model);
  if (params.tag) searchParams.set('tag', params.tag);
  if (params.limit) searchParams.set('limit', String(params.limit));

  const query = searchParams.toString();
  return request<Tool[]>(`/tools/${query ? `?${query}` : ''}`);
}

export function fetchRecommendations(
  payload: RecommendationQuery
): Promise<RecommendationResponse> {
  return request<RecommendationResponse>('/recommend/', {
    method: 'POST',
    body: JSON.stringify(payload),
  });
}

export function fetchSimilarTools(toolId: number, limit = 4): Promise<RecommendationResponse> {
  return request<RecommendationResponse>(`/recommend/similar/${toolId}?limit=${limit}`);
}
