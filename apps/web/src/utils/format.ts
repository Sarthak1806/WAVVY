import { PricingModel } from '../types';

export const PRICING_LABELS: Record<PricingModel, string> = {
  free: 'Free',
  freemium: 'Freemium',
  paid: 'Paid',
  open_source: 'Open Source',
  contact_for_pricing: 'Contact Sales',
};

export function formatPricing(pricing: PricingModel): string {
  return PRICING_LABELS[pricing] ?? pricing;
}
