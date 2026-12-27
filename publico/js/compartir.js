// Botón «Compartir esta página» de las donaciones.
(() => {
  for (const boton of document.querySelectorAll('[data-compartir]')) {
    boton.setAttribute('aria-live', 'polite');
    boton.addEventListener('click', async () => {
      const texto = boton.textContent;
      try {
        if (navigator.share) return await navigator.share({ title: document.title, url: location.href });
        await navigator.clipboard.writeText(location.href);
        boton.textContent = 'Enlace copiado';
        setTimeout(() => { boton.textContent = texto; }, 2000);
      } catch {}
    });
  }
})();
