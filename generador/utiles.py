"""Fechas, plantillas y Markdown."""
import html, json, re, sys, unicodedata
from datetime import date

import markdown
from markdown.extensions.toc import TocExtension

from .config import FUENTE

MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
e = html.escape


def leer_json(n): return json.loads((FUENTE / "datos" / n).read_text("utf-8"))
def fecha(iso): d = date.fromisoformat(iso); return f"{d.day} de {MESES[d.month - 1]} de {d.year}"
def fecha_corta(iso): d = date.fromisoformat(iso); return f"{d.day} {MESES[d.month - 1][:3]} {d.year}"


def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def incluir(t):
    """{{> carpeta/nombre}} se cambia por fuente/partes/carpeta/nombre.html"""
    def f(m):
        p = FUENTE / "partes" / f"{m[1]}.html"
        if not p.exists(): sys.exit(f"ERROR: no existe {p}")
        return incluir(p.read_text("utf-8").rstrip("\n"))
    return re.sub(r"\{\{> ([\w/-]+)\}\}", f, t)


def poner(t, d):
    """{{variable}} se cambia por su valor."""
    def f(m):
        if m[1] not in d: sys.exit(f"ERROR: variable desconocida {{{{{m[1]}}}}}")
        return str(d[m[1]])
    return re.sub(r"\{\{(\w+)\}\}", f, t)


def componente(nombre, /, **d): return poner(incluir(f"{{{{> componentes/{nombre}}}}}"), d)


def md(texto):
    """Markdown a HTML. El HTML crudo se escapa: la wiki la puede editar otra gente."""
    m = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", TocExtension(slugify=lambda t, s: slug(t))])
    m.preprocessors.deregister("html_block")
    m.inlinePatterns.deregister("html")
    r = m.convert(texto)
    r = re.sub(r'(href|src)="(?!https?:|mailto:|[/#\w])[^"]*"', r'\1="#"', r)
    r = re.sub(r'(href|src)="\s*(?:javascript|data|vbscript):[^"]*"', r'\1="#"', r, flags=re.I)
    r = r.replace("<table>", '<div class="tabla" tabindex="0"><table>').replace("</table>", "</table></div>")
    return re.sub(r"<pre>(.*?)</pre>", lambda x: f'<div class="orden"><pre>{x[1]}</pre><button type="button" data-copiar>Copiar</button></div>', r, flags=re.S)


def texto_plano(h):
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<button.*?</button>|<[^>]+>", " ", h))).strip()
    return re.sub(r" ([,.;:])", r"\1", t)
