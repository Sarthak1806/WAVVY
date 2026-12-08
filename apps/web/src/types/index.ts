export type PricingModel =
  | 'free'
  | 'freemium'
  | 'paid'
  | 'open_source'
  | 'contact_for_pricing';

export interface Category {
  id: number;
  name: string;
  slug: string;
  description?: string | null;
}

export interface Tag {
  id: number;
  name: string;
  slug: string;
}

export interface Tool {
  id: number;
  name: string;
  slug: string;
  description: string;
  website_url: string;
  pricing_model: PricingModel;
  rating: number;
  popularity_score: number;
  is_featured: boolean;
  category_id: number;
  created_at: string;
  category?: Category | null;
  tags: Tag[];
}

export interface RecommendationQuery {
  query?: string;
  category_id?: number;
  category_slug?: string;
  pricing_model?: PricingModel;
  tags?: string[];
  limit?: number;
}

export interface RecommendedTool {
  tool: Tool;
  score: number;
  reasons: string[];
}

export interface RecommendationResponse {
  results: RecommendedTool[];
  total: number;
  applied_rules: string[];
}

export interface ToolFilterParams {
  q?: string;
  category_slug?: string;
  pricing_model?: PricingModel;
  tag?: string;
  limit?: number;
}
