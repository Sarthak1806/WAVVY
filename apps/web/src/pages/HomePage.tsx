import { useCallback, useEffect, useMemo, useState } from 'react';
import { FilterPanel } from '../components/discovery/FilterPanel';
import { SearchBar } from '../components/discovery/SearchBar';
import { ActiveTab, Header } from '../components/layout/Header';
import { RecommenderPanel } from '../components/recommendations/RecommenderPanel';
import { ToolCard } from '../components/tools/ToolCard';
import { ToolDetailModal } from '../components/tools/ToolDetailModal';
import { useDebounce } from '../hooks/useDebounce';
import {
  fetchCategories,
  fetchRecommendations,
  fetchTags,
  fetchTools,
} from '../services/api';
import { Category, PricingModel, RecommendedTool, Tag, Tool } from '../types';

const SAVED_STORAGE_KEY = 'wavyy_saved_tools';

function loadSavedTools(): Tool[] {
  try {
    const raw = window.localStorage.getItem(SAVED_STORAGE_KEY);
    return raw ? (JSON.parse(raw) as Tool[]) : [];
  } catch {
    return [];
  }
}

export function HomePage() {
  const [activeTab, setActiveTab] = useState<ActiveTab>('discover');
  const [categories, setCategories] = useState<Category[]>([]);
  const [tags, setTags] = useState<Tag[]>([]);
  const [tools, setTools] = useState<Tool[]>([]);
  const [fallbackRecs, setFallbackRecs] = useState<RecommendedTool[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const [searchText, setSearchText] = useState('');
  const debouncedSearch = useDebounce(searchText, 220);
  const [selectedCategorySlug, setSelectedCategorySlug] = useState('');
  const [selectedPricing, setSelectedPricing] = useState<PricingModel | ''>('');
  const [selectedTag, setSelectedTag] = useState('');
  const [recommenderSeedQuery, setRecommenderSeedQuery] = useState('');

  const [savedTools, setSavedTools] = useState<Tool[]>(loadSavedTools);
  const [inspectedTool, setInspectedTool] = useState<Tool | null>(null);

  const savedIds = useMemo(() => new Set(savedTools.map((t) => t.id)), [savedTools]);

  useEffect(() => {
    try {
      window.localStorage.setItem(SAVED_STORAGE_KEY, JSON.stringify(savedTools));
    } catch {
      // Ignore storage quota errors
    }
  }, [savedTools]);

  useEffect(() => {
    Promise.all([fetchCategories(), fetchTags()])
      .then(([catData, tagData]) => {
        setCategories(catData);
        setTags(tagData);
      })
      .catch((err) => {
        setError(err instanceof Error ? err.message : 'Failed to load catalog metadata');
      });
  }, []);

  const loadCatalog = useCallback(
    async (queryText: string) => {
      setLoading(true);
      setError(null);
      try {
        const data = await fetchTools({
          q: queryText.trim() || undefined,
          category_slug: selectedCategorySlug || undefined,
          pricing_model: selectedPricing || undefined,
          tag: selectedTag || undefined,
          limit: 60,
        });
        setTools(data);

        if (data.length === 0 && (queryText.trim() || selectedCategorySlug || selectedPricing)) {
          const recData = await fetchRecommendations({
            query: queryText.trim() || undefined,
            category_slug: selectedCategorySlug || undefined,
            pricing_model: selectedPricing || undefined,
            limit: 6,
          });
          setFallbackRecs(recData.results);
        } else {
          setFallbackRecs([]);
        }
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load AI tools');
      } finally {
        setLoading(false);
      }
    },
    [selectedCategorySlug, selectedPricing, selectedTag]
  );

  useEffect(() => {
    void loadCatalog(debouncedSearch);
  }, [debouncedSearch, loadCatalog]);

  const toggleSave = (tool: Tool) => {
    setSavedTools((prev) =>
      prev.some((item) => item.id === tool.id)
        ? prev.filter((item) => item.id !== tool.id)
        : [tool, ...prev]
    );
  };

  const resetFilters = () => {
    setSearchText('');
    setSelectedCategorySlug('');
    setSelectedPricing('');
    setSelectedTag('');
  };

  const openRecommenderWithQuery = () => {
    setRecommenderSeedQuery(searchText.trim());
    setActiveTab('recommend');
  };

  return (
    <div className="app-shell">
      <Header
        activeTab={activeTab}
        onSelectTab={setActiveTab}
        savedCount={savedTools.length}
      />

      <main className="container main-content">
        {activeTab === 'discover' && (
          <>
            <section className="hero">
              <h1>Discover the right AI tool or agent for your workflow</h1>
              <p className="muted-text">
                Explore ChatGPT, Antigravity, autonomous coding agents, app builders, research
                copilots, and creative AI tools — or switch to Smart Recommender for scored ranking.
              </p>
              <SearchBar
                value={searchText}
                onChange={setSearchText}
                onSubmit={() => void loadCatalog(searchText)}
              />
            </section>

            <FilterPanel
              categories={categories}
              tags={tags}
              selectedCategorySlug={selectedCategorySlug}
              selectedPricing={selectedPricing}
              selectedTag={selectedTag}
              onSelectCategory={setSelectedCategorySlug}
              onSelectPricing={setSelectedPricing}
              onSelectTag={setSelectedTag}
              onReset={resetFilters}
            />

            {error && <div className="alert-error">{error}</div>}

            <section aria-label="Tool catalog">
              <div className="results-header">
                <h2>
                  {loading
                    ? 'Searching tools...'
                    : `${tools.length} ${tools.length === 1 ? 'Tool' : 'Tools'} Found`}
                </h2>
                {searchText.trim() && (
                  <button
                    type="button"
                    className="link-btn"
                    onClick={openRecommenderWithQuery}
                  >
                    Score &amp; rank &ldquo;{searchText.trim()}&rdquo; in Smart Recommender →
                  </button>
                )}
              </div>

              {!loading && tools.length === 0 ? (
                <div>
                  <div className="empty-state" style={{ marginBottom: '1.25rem' }}>
                    No direct catalog match for your exact filters.{' '}
                    <button type="button" className="link-btn" onClick={resetFilters}>
                      Clear all filters
                    </button>
                  </div>

                  {fallbackRecs.length > 0 && (
                    <div>
                      <div className="results-header">
                        <h3>Recommended Alternatives</h3>
                      </div>
                      <div className="tools-grid">
                        {fallbackRecs.map((item) => (
                          <ToolCard
                            key={item.tool.id}
                            tool={item.tool}
                            isSaved={savedIds.has(item.tool.id)}
                            onToggleSave={toggleSave}
                            onInspect={setInspectedTool}
                            matchScore={item.score}
                            matchReasons={item.reasons}
                          />
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              ) : (
                <div className="tools-grid">
                  {tools.map((tool) => (
                    <ToolCard
                      key={tool.id}
                      tool={tool}
                      isSaved={savedIds.has(tool.id)}
                      onToggleSave={toggleSave}
                      onInspect={setInspectedTool}
                      onTagClick={(slug) =>
                        setSelectedTag((prev) => (prev === slug ? '' : slug))
                      }
                    />
                  ))}
                </div>
              )}
            </section>
          </>
        )}

        {activeTab === 'recommend' && (
          <RecommenderPanel
            categories={categories}
            tags={tags}
            savedIds={savedIds}
            onToggleSave={toggleSave}
            onInspect={setInspectedTool}
            initialQuery={recommenderSeedQuery}
          />
        )}

        {activeTab === 'saved' && (
          <section aria-label="Saved AI tools">
            <div className="results-header">
              <h2>Saved Tools ({savedTools.length})</h2>
            </div>
            {savedTools.length === 0 ? (
              <div className="empty-state">
                You haven&apos;t saved any tools yet. Click ☆ on any tool card to bookmark it.
              </div>
            ) : (
              <div className="tools-grid">
                {savedTools.map((tool) => (
                  <ToolCard
                    key={tool.id}
                    tool={tool}
                    isSaved={true}
                    onToggleSave={toggleSave}
                    onInspect={setInspectedTool}
                  />
                ))}
              </div>
            )}
          </section>
        )}
      </main>

      <ToolDetailModal
        tool={inspectedTool}
        onClose={() => setInspectedTool(null)}
        onSelectTool={(nextTool) => setInspectedTool(nextTool)}
      />
    </div>
  );
}
