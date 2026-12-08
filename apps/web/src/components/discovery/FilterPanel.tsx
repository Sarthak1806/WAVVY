import { Category, PricingModel, Tag } from '../../types';
import { PRICING_LABELS } from '../../utils/format';

interface FilterPanelProps {
  categories: Category[];
  tags: Tag[];
  selectedCategorySlug: string;
  selectedPricing: PricingModel | '';
  selectedTag: string;
  onSelectCategory: (slug: string) => void;
  onSelectPricing: (pricing: PricingModel | '') => void;
  onSelectTag: (slug: string) => void;
  onReset: () => void;
}

const PRICING_OPTIONS: Array<{ value: PricingModel | ''; label: string }> = [
  { value: '', label: 'All Pricing' },
  { value: 'free', label: PRICING_LABELS.free },
  { value: 'freemium', label: PRICING_LABELS.freemium },
  { value: 'open_source', label: PRICING_LABELS.open_source },
  { value: 'paid', label: PRICING_LABELS.paid },
];

export function FilterPanel({
  categories,
  tags,
  selectedCategorySlug,
  selectedPricing,
  selectedTag,
  onSelectCategory,
  onSelectPricing,
  onSelectTag,
  onReset,
}: FilterPanelProps) {
  const hasFilters = Boolean(selectedCategorySlug || selectedPricing || selectedTag);

  return (
    <section className="filter-panel" aria-label="Catalog filters">
      <div className="filter-group">
        <div className="filter-group__header">
          <span className="filter-group__label">Categories</span>
          {hasFilters && (
            <button type="button" className="link-btn" onClick={onReset}>
              Reset filters
            </button>
          )}
        </div>
        <div className="pill-row">
          <button
            type="button"
            className={`pill ${selectedCategorySlug === '' ? 'pill--active' : ''}`}
            onClick={() => onSelectCategory('')}
          >
            All Categories
          </button>
          {categories.map((cat) => (
            <button
              key={cat.id}
              type="button"
              className={`pill ${selectedCategorySlug === cat.slug ? 'pill--active' : ''}`}
              onClick={() =>
                onSelectCategory(selectedCategorySlug === cat.slug ? '' : cat.slug)
              }
            >
              {cat.name}
            </button>
          ))}
        </div>
      </div>

      <div className="filter-row-split">
        <div className="filter-group">
          <span className="filter-group__label">Pricing Model</span>
          <div className="pill-row">
            {PRICING_OPTIONS.map((opt) => (
              <button
                key={opt.label}
                type="button"
                className={`pill ${selectedPricing === opt.value ? 'pill--active' : ''}`}
                onClick={() => onSelectPricing(opt.value)}
              >
                {opt.label}
              </button>
            ))}
          </div>
        </div>

        <div className="filter-group">
          <span className="filter-group__label">Popular Tags</span>
          <div className="pill-row">
            {tags.slice(0, 12).map((tag) => (
              <button
                key={tag.id}
                type="button"
                className={`pill pill--sm ${selectedTag === tag.slug ? 'pill--active' : ''}`}
                onClick={() => onSelectTag(selectedTag === tag.slug ? '' : tag.slug)}
              >
                #{tag.name}
              </button>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
