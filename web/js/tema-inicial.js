// Se carga en el <head>, antes de pintar, para que el modo noche no parpadee.
(function () {
  var t;
  try { t = localStorage.theme; } catch (e) {}
  if (t === 'dark' || (!t && matchMedia('(prefers-color-scheme: dark)').matches)) document.documentElement.classList.add('dark');
})();
