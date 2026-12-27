// Botones «Copiar» de los comandos.
(() => {
  for (const boton of document.querySelectorAll('[data-copiar]')) {
    boton.setAttribute('aria-live', 'polite');
    boton.addEventListener('click', async () => {
      const codigo = boton.previousElementSibling;
      try {
        await navigator.clipboard.writeText(codigo.textContent);
        boton.textContent = 'Copiado';
      } catch {
        getSelection().selectAllChildren(codigo);
        boton.textContent = 'Usa Ctrl+C';
      }
      setTimeout(() => { boton.textContent = 'Copiar'; }, 2000);
    });
  }
})();
