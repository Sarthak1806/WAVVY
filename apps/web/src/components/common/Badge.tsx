import React from 'react';

interface BadgeProps {
  children: React.ReactNode;
  variant?: 'default' | 'accent' | 'success' | 'warning' | 'muted';
  onClick?: () => void;
  active?: boolean;
}

export function Badge({
  children,
  variant = 'default',
  onClick,
  active = false,
}: BadgeProps) {
  const classes = [
    'badge',
    `badge--${variant}`,
    onClick ? 'badge--clickable' : '',
    active ? 'badge--active' : '',
  ]
    .filter(Boolean)
    .join(' ');

  if (onClick) {
    return (
      <button type="button" className={classes} onClick={onClick}>
        {children}
      </button>
    );
  }

  return <span className={classes}>{children}</span>;
}
