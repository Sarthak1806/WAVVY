/**
 * Shared Type Definitions between Frontend and Backend (MVP)
 */

export type PricingModel = 'free' | 'freemium' | 'paid' | 'contact_for_pricing';

export interface ToolBase {
  id: string;
  name: string;
  slug: string;
  description: string;
  websiteUrl: string;
  pricingModel: PricingModel;
  categoryId: string;
  tags: string[];
}
