import React, { useCallback, useEffect, useState } from 'react';
import { useDebounce } from '../../hooks/useDebounce';
import { fetchRecommendations } from '../../services/api';
import {
  Category,
  PricingModel,
  RecommendationResponse,
  Tag,
  Tool,
} from '../../types';
import { ToolCard } from '../tools/ToolCard';

interface RecommenderPanelProps {
  categories: Category[];
  tags: Tag[];
  savedIds: Set<number>;
  onToggleSave: (tool: Tool) => void;
  onInspect: (tool: Tool) => void;
  initialQuery?: string;
}

const QUICK_PROMPTS = [
  'autonomous coding agent',
  'chatgpt assistant',
  'antigravity ide',
  'image creation',
  'full-stack app builder',
  'free research pdf',
  'video and voice ai',
];

export function RecommenderPanel({
  categories,
  tags,
  savedIds,
  onToggleSave,
  onInspect,
  initialQuery = '',
}: RecommenderPanelProps) {
  const [query, setQuery] = useState(initialQuery);
  const debouncedQuery = useDebounce(query, 250);
  const [categorySlug, setCategorySlug] = useState('');
  const [pricingModel, setPricingModel] = useState<PricingModel | ''>('');
  const [selectedTags, setSelectedTags] = useState<string[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [response, setResponse] = useState<RecommendationResponse | null>(null);

  const runRecommend = useCallback(
    async (opts?: {
      query?: string;
      categorySlug?: string;
      pricingModel?: PricingModel | '';
      selectedTags?: string[];
    }) => {
      const q = (opts?.query !== undefined ? opts.query : query).trim();
      const cat = opts?.categorySlug !== undefined ? opts.categorySlug : categorySlug;
      const pricing =
        opts?.pricingModel !== undefined ? opts.pricingModel : pricingModel;
      const tagList =
        opts?.selectedTags !== undefined ? opts.selectedTags : selectedTags;

      setLoading(true);
      setError(null);
      try {
        const data = await fetchRecommendations({
          query: q || undefined,
          category_slug: cat || undefined,
          pricing_model: pricing || undefined,
          tags: tagList.length > 0 ? tagList : undefined,
          limit: 9,
        });
        setResponse(data);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to fetch recommendations');
      } finally {
        setLoading(false);
      }
    },
    [query, categorySlug, pricingModel, selectedTags]
  );

  useEffect(() => {
    if (initialQuery) {
      setQuery(initialQuery);
    }
  }, [initialQuery]);

  // Auto-run on initial mount and whenever debounced query or filters change
  useEffect(() => {
    void runRecommend({
      query: debouncedQuery,
      categorySlug,
      pricingModel,
      selectedTags,
    });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [debouncedQuery, categorySlug, pricingModel, selectedTags]);

  const toggleTag = (slug: string) => {
    setSelectedTags((prev) =>
      prev.includes(slug) ? prev.filter((item) => item !== slug) : [...prev, slug]
    );
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    void runRecommend();
  };

  const handleReset = () => {
    setQuery('');
    setCategorySlug('');
    setPricingModel('');
    setSelectedTags([]);
  };

  const hasFilters = Boolean(
    query.trim() || categorySlug || pricingModel || selectedTags.length > 0
  );

  return (
    <section className="recommender">
      <div className="recommender__intro">
        <h2>Rule-Based AI Tool &amp; Agent Recommender</h2>
        <p className="muted-text">
          Describe what you want to build or automate. WAVYY ranks matching AI tools and agents
          using normalized keywords, synonyms, category matching, tag overlap, and ratings.
        </p>
      </div>

      <form className="recommender__form" onSubmit={handleSubmit}>
        <div className="form-field">
          <label htmlFor="rec-query">What are you trying to build or automate?</label>
          <input
            id="rec-query"
            type="text"
            className="search-bar__input"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="e.g. autonomous coding agent, ChatGPT, Antigravity, image creation, voice..."
          />
          <div className="pill-row">
            {QUICK_PROMPTS.map((prompt) => (
              <button
                key={prompt}
                type="button"
                className={`pill pill--sm ${query.trim() === prompt ? 'pill--active' : ''}`}
                onClick={() => {
                  setQuery(prompt);
                  void runRecommend({ query: prompt });
                }}
              >
                Try: {prompt}
              </button>
            ))}
          </div>
        </div>

        <div className="form-row">
          <div className="form-field">
            <label htmlFor="rec-category">Category</label>
            <select
              id="rec-category"
              className="select-input"
              value={categorySlug}
              onChange={(e) => setCategorySlug(e.target.value)}
            >
              <option value="">Any Category</option>
              {categories.map((cat) => (
                <option key={cat.id} value={cat.slug}>
                  {cat.name}
                </option>
              ))}
            </select>
          </div>

          <div className="form-field">
            <label htmlFor="rec-pricing">Pricing Preference</label>
            <select
              id="rec-pricing"
              className="select-input"
              value={pricingModel}
              onChange={(e) => setPricingModel(e.target.value as PricingModel | '')}
            >
              <option value="">Any Pricing</option>
              <option value="free">Free</option>
              <option value="freemium">Freemium</option>
              <option value="open_source">Open Source</option>
              <option value="paid">Paid</option>
            </select>
          </div>
        </div>

        <div className="form-field">
          <span className="filter-group__label">Preferred Capabilities / Tags</span>
          <div className="pill-row">
            {tags.slice(0, 20).map((tag) => (
              <button
                key={tag.id}
                type="button"
                className={`pill pill--sm ${
                  selectedTags.includes(tag.slug) ? 'pill--active' : ''
                }`}
                onClick={() => toggleTag(tag.slug)}
              >
                #{tag.name}
              </button>
            ))}
          </div>
        </div>

        <div className="recommender__submit-row" style={{ gap: '0.6rem' }}>
          {hasFilters && (
            <button type="button" className="btn btn--ghost" onClick={handleReset}>
              Reset
            </button>
          )}
          <button type="submit" className="btn btn--primary" disabled={loading}>
            {loading ? 'Ranking tools...' : 'Get Recommendations'}
          </button>
        </div>
      </form>

      {error && <div className="alert-error">{error}</div>}

      {response && (
        <div className="recommender__results">
          <div className="results-header">
            <h3>
              {loading
                ? 'Updating recommendations...'
                : `${response.total} Recommended ${response.total === 1 ? 'Tool' : 'Tools'}`}
            </h3>
            <span className="muted-text">
              Rules applied: {response.applied_rules.join(', ')}
            </span>
          </div>

          {response.results.length === 0 ? (
            <div className="empty-state">
              No tools matched the selected filters.{' '}
              <button type="button" className="link-btn" onClick={handleReset}>
                Reset recommender
              </button>
            </div>
          ) : (
            <div className="tools-grid">
              {response.results.map((item) => (
                <ToolCard
                  key={item.tool.id}
                  tool={item.tool}
                  isSaved={savedIds.has(item.tool.id)}
                  onToggleSave={onToggleSave}
                  onInspect={onInspect}
                  matchScore={item.score}
                  matchReasons={item.reasons}
                />
              ))}
            </div>
          )}
        </div>
      )}
    </section>
  );
}
