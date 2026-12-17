(() => {
  const root = document.documentElement;
  const toggle = document.getElementById('theme-toggle');
  const setTheme = (dark) => {
    if (dark) root.setAttribute('data-theme','dark');
    else root.removeAttribute('data-theme');
    toggle.setAttribute('aria-pressed', String(dark));
    toggle.textContent = dark ? '☀' : '☾';
  };
  let saved;
  try { saved = localStorage.getItem('theme'); } catch (_) {}
  setTheme(saved ? saved === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches);
  toggle.addEventListener('click', () => {
    const dark = root.getAttribute('data-theme') !== 'dark';
    setTheme(dark);
    try { localStorage.setItem('theme',dark ? 'dark' : 'light'); } catch (_) {}
  });
  // Only display the original portrait when the owner has uploaded it.
  const portrait = document.getElementById('portrait');
  if (portrait) {
    const image = portrait.querySelector('img');
    const reveal = () => { if (image.naturalWidth > 0) portrait.hidden = false; };
    image.addEventListener('load',reveal);
    if (image.complete) reveal();
  }
  const filter = document.getElementById('pub-filter');
  if (filter) filter.addEventListener('input', () => {
    const query = filter.value.trim().toLowerCase();
    let count = 0;
    document.querySelectorAll('.pub-year').forEach(group => {
      let visible = 0;
      group.querySelectorAll('.pub-entry').forEach(entry => {
        entry.hidden = !entry.textContent.toLowerCase().includes(query);
        if (!entry.hidden) { visible++; count++; }
      });
      group.hidden = visible === 0;
    });
    const status = document.getElementById('filter-status');
    status.hidden = query === '';
    status.textContent = count + ' matching publication' + (count === 1 ? '' : 's');
  });
  document.getElementById('print-page')?.addEventListener('click', () => window.print());
})();
