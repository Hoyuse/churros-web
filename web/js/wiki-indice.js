// Índice de la wiki, compartido por el buscador y los enlaces viejos.
// Se carga como <script> y no con fetch para que también funcione al abrir el sitio con doble clic.
window.Wiki = (() => {
  const raiz = document.documentElement.dataset.raiz;
  const llano = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/wi-fi/g, 'wifi');
  let carga;
  const cargar = () => carga ??= new Promise((bien, mal) => {
    const s = document.createElement('script');
    s.src = `${raiz}wiki/indice.js`;
    s.onload = () => bien(window.INDICE_WIKI.map(a => ({ ...a, url: raiz + a.u, lt: llano(a.t), lh: llano(a.h), lx: llano(a.x) })));
    s.onerror = () => { s.remove(); mal(); };
    document.head.append(s);
  }).catch(() => { carga = null; return null; });
  return { cargar, llano };
})();
