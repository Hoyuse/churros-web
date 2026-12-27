// Enlaces de la wiki anterior: wiki.html?article=Título lleva al artículo; si no existe, lo busca.
(() => {
  const viejo = new URLSearchParams(location.search).get('article');
  if (!viejo) return;
  const { cargar, llano } = window.Wiki;
  const plano = t => llano(t).replace(/[^a-z0-9]+/g, '');
  cargar().then(indice => {
    const a = indice?.find(x => plano(x.t) === plano(viejo) || plano(x.u.slice(5, -5)) === plano(viejo));
    if (a) return location.replace(a.url);
    const campo = document.querySelector('.buscador input');
    campo.value = viejo;
    campo.dispatchEvent(new Event('input'));
  });
})();
