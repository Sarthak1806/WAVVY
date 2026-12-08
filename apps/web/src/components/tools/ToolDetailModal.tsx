import { useEffect, useState } from 'react';
import { fetchSimilarTools } from '../../services/api';
import { RecommendedTool, Tool } from '../../types';
import { formatPricing } from '../../utils/format';
import { Badge } from '../common/Badge';

interface ToolDetailModalProps {
  tool: Tool | null;
  onClose: () => void;
  onSelectTool: (tool: Tool) => void;
}

export function ToolDetailModal({ tool, onClose, onSelectTool }: ToolDetailModalProps) {
  const [similar, setSimilar] = useState<RecommendedTool[]>([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!tool) return;
    let cancelled = false;
    setLoading(true);
    fetchSimilarTools(tool.id, 4)
      .then((res) => {
        if (!cancelled) setSimilar(res.results);
      })
      .catch(() => {
        if (!cancelled) setSimilar([]);
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });

    return () => {
      cancelled = true;
    };
  }, [tool]);

  if (!tool) return null;

  return (
    <div className="modal-backdrop" role="dialog" aria-modal="true" onClick={onClose}>
      <div className="modal" onClick={(e) => e.stopPropagation()}>
        <div className="modal__header">
          <div>
            <span className="tool-card__category">
              {tool.category?.name ?? 'AI Tool'}
            </span>
            <h2 className="modal__title">{tool.name}</h2>
          </div>
          <button type="button" className="btn btn--ghost" onClick={onClose}>
            Close ✕
          </button>
        </div>

        <div className="modal__meta">
          <Badge variant="accent">{formatPricing(tool.pricing_model)}</Badge>
          <span>Rating: ★ {tool.rating.toFixed(1)}</span>
          <span>Popularity: {tool.popularity_score}</span>
        </div>

        <p className="modal__desc">{tool.description}</p>

        <div className="tool-card__tags">
          {tool.tags.map((tag) => (
            <Badge key={tag.id} variant="muted">
              #{tag.name}
            </Badge>
          ))}
        </div>

        <div className="modal__cta">
          <a
            href={tool.website_url}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn--primary"
          >
            Open Official Website ↗
          </a>
        </div>

        <hr className="modal__divider" />

        <div className="modal__similar">
          <h3>Similar Recommended Tools</h3>
          {loading ? (
            <p className="muted-text">Finding similar tools...</p>
          ) : similar.length === 0 ? (
            <p className="muted-text">No similar tools found in catalog yet.</p>
          ) : (
            <div className="similar-list">
              {similar.map((item) => (
                <button
                  key={item.tool.id}
                  type="button"
                  className="similar-item"
                  onClick={() => onSelectTool(item.tool)}
                >
                  <div className="similar-item__top">
                    <strong>{item.tool.name}</strong>
                    <span className="tool-card__score">Score {item.score.toFixed(1)}</span>
                  </div>
                  <div className="similar-item__reasons">{item.reasons.join(' · ')}</div>
                </button>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
