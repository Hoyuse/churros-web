# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown>=3.6"]
# ///
"""Genera el sitio a partir de fuente/.   Uso: uv run construir.py

  publico/   para subir al servidor de churroslinux.org
  web/       el mismo sitio con rutas relativas: se abre con doble clic en web/index.html

Las dos carpetas se borran y se vuelven a crear cada vez: no edites ahí.
"""
from generador import blog, equipo, grafico, salida, versiones, wiki
from generador.config import DESCARGAS, REPO

VALORES = versiones.valores() | blog.valores() | wiki.valores() | {
    "equipo": equipo.lista(), "grafico": grafico.figura(), "descargas": DESCARGAS, "repo": REPO}

paginas = salida.paginas_fijas(VALORES) + wiki.paginas()
salida.publicar(paginas, wiki.indice_busqueda(), blog.ENTRADAS)
print(f"{len(paginas)} páginas en publico/ y web/ (ChurrOS {versiones.V}, {len(wiki.ARTS)} artículos de wiki)")
