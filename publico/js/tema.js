// Botón de modo noche. La elección se guarda en el navegador.
(() => {
  const raiz = document.documentElement;
  const luz = document.querySelector('.luz');
  const color = document.querySelector('meta[name=theme-color]');

  function pintar() {
    const oscuro = raiz.classList.contains('dark');
    luz.setAttribute('aria-pressed', oscuro);
    color.content = oscuro ? '#4a3343' : '#fef5d6';
  }
  luz.addEventListener('click', () => {
    const oscuro = raiz.classList.toggle('dark');
    try { localStorage.theme = oscuro ? 'dark' : 'light'; } catch {}
    pintar();
  });
  pintar();
})();
