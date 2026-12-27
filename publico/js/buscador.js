// Buscador de la wiki: puntúa título, subtítulos y texto. Ctrl+K lo enfoca y ?q= lo rellena.
(() => {
  const { cargar, llano } = window.Wiki;
  const campo = document.querySelector('.buscador input');
  const caja = document.querySelector('.resultados');
  const aviso = t => { const p = document.createElement('p'); p.textContent = t; caja.replaceChildren(p); };

  function puntuar(a, palabras) {
    let puntos = 0;
    for (const p of palabras) {
      const n = (a.lt.includes(p) ? 20 : 0) + (a.lh.includes(p) ? 6 : 0) + Math.min(5, a.lx.split(p).length - 1);
      if (!n) return 0;
      puntos += n;
    }
    return puntos;
  }

  function resultado(a, palabra) {
    const enlace = document.createElement('a'), titulo = document.createElement('strong');
    const pos = Math.max(0, a.lx.indexOf(palabra) - 40);
    const ini = pos ? a.x.indexOf(' ', pos) + 1 : 0;
    enlace.href = a.url;
    titulo.textContent = a.t;
    enlace.append(titulo, (ini ? '…' : '') + a.x.slice(ini, ini + 130).replace(/\s\S*$/, '') + '…');
    return enlace;
  }

  async function buscar() {
    const q = llano(campo.value.trim());
    caja.hidden = q.length < 2;
    if (caja.hidden) return;
    const indice = await cargar();
    if (q !== llano(campo.value.trim())) return; // ya escribieron otra cosa
    if (!indice) return aviso('No se pudo cargar el buscador. Revisa tu conexión o usa la lista de abajo.');
    const palabras = q.split(/\s+/);
    const lista = indice.map(a => ({ a, puntos: puntuar(a, palabras) })).filter(r => r.puntos)
      .sort((x, y) => y.puntos - x.puntos).slice(0, 8);
    if (!lista.length) return aviso('Nada con esas palabras. Prueba con una sola o pregunta en Discord.');
    caja.replaceChildren(...lista.map(({ a }) => resultado(a, palabras[0])));
  }

  campo.addEventListener('focus', cargar);
  campo.addEventListener('input', buscar);
  campo.form.addEventListener('submit', ev => { ev.preventDefault(); caja.querySelector('a')?.click(); });
  addEventListener('keydown', ev => {
    if ((ev.ctrlKey || ev.metaKey) && ev.key.toLowerCase() === 'k') { ev.preventDefault(); campo.focus(); }
  });
  const q = new URLSearchParams(location.search).get('q');
  if (q) { campo.value = q; buscar(); }
})();
