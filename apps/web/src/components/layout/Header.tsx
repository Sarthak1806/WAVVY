export type ActiveTab = 'discover' | 'recommend' | 'saved';

interface HeaderProps {
  activeTab: ActiveTab;
  onSelectTab: (tab: ActiveTab) => void;
  savedCount: number;
}

export function Header({ activeTab, onSelectTab, savedCount }: HeaderProps) {
  return (
    <header className="header">
      <div className="container header__inner">
        <div className="brand">
          <div className="brand__logo" aria-hidden="true">
            W
          </div>
          <div>
            <div className="brand__name">WAVYY</div>
            <div className="brand__tagline">AI Tool Discovery &amp; Recommendations</div>
          </div>
        </div>

        <nav className="nav" aria-label="Primary navigation">
          <button
            type="button"
            className={`nav__btn ${activeTab === 'discover' ? 'nav__btn--active' : ''}`}
            onClick={() => onSelectTab('discover')}
          >
            Discover Catalog
          </button>
          <button
            type="button"
            className={`nav__btn ${activeTab === 'recommend' ? 'nav__btn--active' : ''}`}
            onClick={() => onSelectTab('recommend')}
          >
            Smart Recommender
          </button>
          <button
            type="button"
            className={`nav__btn ${activeTab === 'saved' ? 'nav__btn--active' : ''}`}
            onClick={() => onSelectTab('saved')}
          >
            Saved ({savedCount})
          </button>
        </nav>
      </div>
    </header>
  );
}
