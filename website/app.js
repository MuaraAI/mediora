(() => {
  const root = document.documentElement;
  const themeBtn = document.getElementById('theme-toggle');
  const langBtn = document.getElementById('lang-toggle');

  const savedTheme = localStorage.getItem('mediora-theme') || 'dark';
  root.setAttribute('data-theme', savedTheme);
  themeBtn.textContent = savedTheme === 'dark' ? 'Light' : 'Dark';

  themeBtn.addEventListener('click', () => {
    const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    localStorage.setItem('mediora-theme', next);
    themeBtn.textContent = next === 'dark' ? 'Light' : 'Dark';
  });

  let lang = localStorage.getItem('mediora-lang') || 'en';
  const applyLang = () => {
    document.querySelectorAll('[data-en]').forEach((el) => {
      el.textContent = lang === 'id' ? el.dataset.id : el.dataset.en;
    });
    langBtn.textContent = lang === 'en' ? 'ID' : 'EN';
  };
  applyLang();

  langBtn.addEventListener('click', () => {
    lang = lang === 'en' ? 'id' : 'en';
    localStorage.setItem('mediora-lang', lang);
    applyLang();
  });

  // Copy buttons
  document.querySelectorAll('[data-copy]').forEach((btn) => {
    btn.addEventListener('click', async () => {
      const target = document.getElementById(btn.dataset.copy);
      if (!target) return;
      await navigator.clipboard.writeText(target.textContent.trim());
      const prev = btn.textContent;
      btn.textContent = 'Copied';
      setTimeout(() => { btn.textContent = prev; }, 1400);
    });
  });

  // Code tabs
  const tabBtns = document.querySelectorAll('.tab-btn');
  const panels = document.querySelectorAll('[data-panel]');
  tabBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      tabBtns.forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      panels.forEach((p) => {
        p.classList.toggle('hidden', p.dataset.panel !== btn.dataset.tab);
      });
    });
  });
})();
