// Dato del momento: usa la función /api/distrowatch que ya existe en el servidor de churroslinux.org.
// En cualquier otro lugar se queda el dato guardado en fuente/datos/distrowatch.json.
(() => {
  if (!location.hostname.endsWith('churroslinux.org')) return;
  const poner = (sel, texto) => { document.querySelector(sel).textContent = texto; };
  fetch('/api/distrowatch').then(r => r.ok ? r.json() : Promise.reject()).then(d => {
    if (!d.popularityRank || !d.pageHitsPerDay) return;
    poner('[data-puesto]', d.popularityRank);
    poner('[data-visitas]', d.pageHitsPerDay);
    poner('[data-fecha]', 'Dato de hoy.');
  }).catch(() => {});
})();
