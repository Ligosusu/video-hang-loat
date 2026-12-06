(() => {
  'use strict';

  const root = document.documentElement;
  const key = 'vhl-theme';
  const media = window.matchMedia('(prefers-color-scheme: dark)');
  const readPreference = () => {
    try {
      const saved = localStorage.getItem(key);
      return saved === 'light' || saved === 'dark' ? saved : null;
    } catch (_) {
      return null;
    }
  };
  const currentTheme = () => root.dataset.theme === 'dark' ? 'dark' : 'light';
  const updateButtons = () => {
    const dark = currentTheme() === 'dark';
    document.querySelectorAll('[data-theme-toggle]').forEach((button) => {
      button.setAttribute('aria-pressed', String(dark));
      button.setAttribute('aria-label', dark ? 'Chuyển sang chế độ sáng' : 'Chuyển sang chế độ tối');
      button.title = dark ? 'Chuyển sang chế độ sáng' : 'Chuyển sang chế độ tối';
      button.querySelector('[data-theme-icon="sun"]')?.toggleAttribute('hidden', dark);
      button.querySelector('[data-theme-icon="moon"]')?.toggleAttribute('hidden', !dark);
    });
    const color = document.querySelector('meta[name="theme-color"]');
    if (color) color.setAttribute('content', dark ? '#0b1020' : '#f3f5f8');
  };
  const apply = (theme, persist) => {
    root.dataset.theme = theme;
    if (persist) {
      try { localStorage.setItem(key, theme); } catch (_) { /* Theme still works if storage is unavailable. */ }
    }
    updateButtons();
  };

  document.querySelectorAll('[data-theme-toggle]').forEach((button) => {
    button.addEventListener('click', () => apply(currentTheme() === 'dark' ? 'light' : 'dark', true));
  });
  updateButtons();

  media.addEventListener?.('change', (event) => {
    if (!readPreference()) apply(event.matches ? 'dark' : 'light', false);
  });
})();
