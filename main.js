(() => {
  const buttons = document.querySelectorAll('[data-set-language]');
  function setLanguage(language, updateURL = false) {
    const lang = language === 'zh' ? 'zh' : 'en';
    document.documentElement.dataset.language = lang;
    document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
    document.title = lang === 'zh' ? '韩荣铎 | Rongduo Han' : 'Rongduo Han | 韩荣铎';
    document.querySelector('meta[name="description"]').content = lang === 'zh'
      ? '韩荣铎，南开大学博士研究生。研究大模型与智能体、空间生物学及科研系统。'
      : 'Rongduo Han — LLM agents, spatial biology, and research systems. Doctoral student at Nankai University.';
    buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.setLanguage === lang)));
    try { localStorage.setItem('homepage-language', lang); } catch (_) {}
    if (updateURL) {
      const url = new URL(location.href);
      url.searchParams.set('lang', lang);
      history.replaceState(null, '', url);
    }
  }
  let saved;
  try { saved = localStorage.getItem('homepage-language'); } catch (_) {}
  const requested = new URLSearchParams(location.search).get('lang');
  setLanguage(requested === 'zh' || requested === 'en' ? requested : saved || 'en');
  buttons.forEach(button => button.addEventListener('click', () => setLanguage(button.dataset.setLanguage, true)));
})();
