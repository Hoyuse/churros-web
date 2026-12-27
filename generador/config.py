"""Direcciones, carpetas y menú del sitio."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FUENTE = RAIZ / "fuente"
SITIO = "https://www.churroslinux.org"
REPO = "https://github.com/ChurrOS-GNU-Linux/ChurrOS"
DESCARGAS = "https://download.churroslinux.org"
CLAVE_MINISIGN = "RWT+ogBkrQbs+jBYJykpZ2DuSFgh9nSHdS6KmnUU+wFQUQsotjpGfzYH"
NAV = [("/download.html", "Descargar"), ("/wiki.html", "Wiki"), ("/blog.html", "Blog"), ("/about.html", "Equipo"), ("/#preguntas", "Preguntas")]
# Van en todas las páginas; las demás hojas y guiones se piden en la cabecera de cada página.
ESTILOS_COMUNES = ["base", "componentes", "cabecera", "pie"]
GUIONES_COMUNES = ["tema"]
