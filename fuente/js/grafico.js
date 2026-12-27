// Gráfico de DistroWatch: la mira sigue al puntero o a las flechas del teclado.
(() => {
  const trazo = document.querySelector('.trazo');
  if (!trazo) return;
  const serie = JSON.parse(document.querySelector('.serie').textContent);
  const mira = trazo.querySelector('.mira'), globo = trazo.querySelector('.globo');
  let i = serie.length - 1;
  const mostrar = n => {
    i = Math.max(0, Math.min(serie.length - 1, n));
    const d = serie[i], valor = document.createElement('strong');
    valor.textContent = `${d.v} visitas`;
    globo.replaceChildren(valor, `${d.f}, puesto ${d.p}`);
    mira.hidden = globo.hidden = false;
    mira.style.left = d.x + '%';
    const x = d.x / 100 * trazo.clientWidth, w = globo.offsetWidth;
    globo.style.left = (x + w + 12 > trazo.clientWidth ? Math.max(x - w - 12, -30) : x + 12) + 'px';
  };
  const ocultar = () => { mira.hidden = globo.hidden = true; };
  const mover = ev => {
    const r = trazo.getBoundingClientRect(), x = (ev.clientX - r.left) / r.width * 100;
    mostrar(serie.reduce((m, d, n) => Math.abs(d.x - x) < Math.abs(serie[m].x - x) ? n : m, 0));
  };
  trazo.addEventListener('pointermove', mover);
  trazo.addEventListener('pointerdown', mover);
  trazo.addEventListener('pointerleave', ocultar);
  trazo.addEventListener('focus', () => mostrar(i));
  trazo.addEventListener('blur', ocultar);
  trazo.addEventListener('keydown', ev => {
    const n = { ArrowLeft: i - 1, ArrowRight: i + 1, Home: 0, End: serie.length - 1 }[ev.key];
    if (n !== undefined) { ev.preventDefault(); mostrar(n); }
  });
})();
