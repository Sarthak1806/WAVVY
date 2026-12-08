import { Tool } from '../../types';
import { formatPricing } from '../../utils/format';
import { Badge } from '../common/Badge';

interface ToolCardProps {
  tool: Tool;
  isSaved: boolean;
  onToggleSave: (tool: Tool) => void;
  onInspect: (tool: Tool) => void;
  onTagClick?: (tagSlug: string) => void;
  matchReasons?: string[];
  matchScore?: number;
}

export function ToolCard({
  tool,
  isSaved,
  onToggleSave,
  onInspect,
  onTagClick,
  matchReasons,
  matchScore,
}: ToolCardProps) {
  const pricingVariant =
    tool.pricing_model === 'free' || tool.pricing_model === 'open_source'
      ? 'success'
      : tool.pricing_model === 'freemium'
      ? 'accent'
      : 'warning';

  return (
    <article className="tool-card">
      <div className="tool-card__top">
        <div>
          <div className="tool-card__meta-row">
            {tool.category && <span className="tool-card__category">{tool.category.name}</span>}
            {tool.is_featured && <Badge variant="accent">Featured</Badge>}
          </div>
          <h3 className="tool-card__title">{tool.name}</h3>
        </div>

        <div className="tool-card__actions-top">
          <Badge variant={pricingVariant}>{formatPricing(tool.pricing_model)}</Badge>
          <button
            type="button"
            className={`icon-btn ${isSaved ? 'icon-btn--saved' : ''}`}
            onClick={() => onToggleSave(tool)}
            aria-label={isSaved ? `Remove ${tool.name} from saved` : `Save ${tool.name}`}
            title={isSaved ? 'Saved' : 'Save tool'}
          >
            {isSaved ? '★' : '☆'}
          </button>
        </div>
      </div>

      <p className="tool-card__desc">{tool.description}</p>

      {matchReasons && matchReasons.length > 0 && (
        <div className="tool-card__reasons">
          <span className="tool-card__score">
            Score {matchScore !== undefined ? matchScore.toFixed(1) : ''}
          </span>
          <span className="tool-card__reason-text">{matchReasons.join(' · ')}</span>
        </div>
      )}

      <div className="tool-card__tags">
        {tool.tags.map((tag) => (
          <Badge
            key={tag.id}
            variant="muted"
            onClick={onTagClick ? () => onTagClick(tag.slug) : undefined}
          >
            #{tag.name}
          </Badge>
        ))}
      </div>

      <div className="tool-card__footer">
        <span className="tool-card__rating">
          ★ {tool.rating.toFixed(1)} · Popularity {tool.popularity_score}
        </span>

        <div className="tool-card__links">
          <button type="button" className="btn btn--ghost" onClick={() => onInspect(tool)}>
            Details &amp; Similar
          </button>
          <a
            href={tool.website_url}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn--primary"
          >
            Visit ↗
          </a>
        </div>
      </div>
    </article>
  );
}
