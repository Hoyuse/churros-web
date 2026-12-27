"""Arma cada página con la plantilla y escribe publico/ y web/."""
import json, re, shutil
from hashlib import sha1

from .config import ESTILOS_COMUNES, FUENTE, GUIONES_COMUNES, NAV, RAIZ, SITIO
from .utiles import e, incluir, poner

PLANTILLA = incluir((FUENTE / "plantilla.html").read_text("utf-8"))
_h = sha1()
for _p in sorted([*(FUENTE / "css").glob("*.css"), *(FUENTE / "js").glob("*.js")]): _h.update(_p.read_bytes())
HUELLA = _h.hexdigest()[:8]  # cambia con el CSS o el JS, así el navegador no usa uno viejo


def paginas_fijas(valores):
    r = []
    for p in sorted((FUENTE / "paginas").glob("*.html")):
        cab, cuerpo = p.read_text("utf-8").split("\n---\n", 1)
        c = dict(l.split(": ", 1) for l in cab.splitlines())
        r.append({"ruta": p.name, "titulo": poner(c["titulo"], valores), "descripcion": poner(c["descripcion"], valores),
                  "cuerpo": poner(incluir(cuerpo), valores), "estilos": c.get("estilos", "").split(), "guiones": c.get("guiones", "").split()})
    return r


def canonica(ruta): return "/" if ruta == "index.html" else f"/{ruta}"


def armar(p):
    ruta = p["ruta"]
    activa = "/wiki.html" if ruta.startswith("wiki") else canonica(ruta)
    hojas = [f'<link rel="stylesheet" href="/css/{n}.css?v={HUELLA}">' for n in ESTILOS_COMUNES + p["estilos"]]
    hojas.append(f'<link rel="stylesheet" href="/css/impresion.css?v={HUELLA}" media="print">')
    return poner(PLANTILLA, {
        "titulo": e(p["titulo"]), "descripcion": e(p["descripcion"]), "canonica": SITIO + canonica(ruta), "cuerpo": p["cuerpo"],
        "nav": "".join(f'<a href="{u}"{" aria-current=page" if u == activa else ""}>{t}</a>' for u, t in NAV),
        "robots": '<meta name="robots" content="noindex">' if ruta == "404.html" else "",
        "clase": "portada" if ruta in ("index.html", "404.html") else "interior",
        "hojas": "\n".join(hojas),
        "guiones": "\n".join(f'<script src="/js/{n}.js?v={HUELLA}" defer></script>' for n in GUIONES_COMUNES + p["guiones"])})


def relativa(html, ruta):
    """Cambia las rutas /algo por relativas para abrir la página desde el disco."""
    base = "../" * ruta.count("/")
    def attr(m):
        destino = m[2]
        if not destino or destino[0] == "#": destino = "index.html" + destino
        return f'{m[1]}="{base}{destino}"'
    html = re.sub(r"<[a-z][^>]*>", lambda t: re.sub(r'\b(href|src|srcset|action|data-raiz)="/(?!/)([^"]*)"', attr, t[0]) if "data-raiz" not in t[0] else t[0].replace('data-raiz="/"', f'data-raiz="{base}"'), html)
    # el navegador bloquea la precarga y el manifiesto si la página no viene de un servidor
    return re.sub(r'<link rel="(?:preload|manifest)"[^>]*>\n?', "", html)


def copiar_archivos(fuera, indice):
    if fuera.exists(): shutil.rmtree(fuera)
    shutil.copytree(FUENTE / "estaticos", fuera)
    for d in ("css", "js"): shutil.copytree(FUENTE / d, fuera / d)
    (fuera / "wiki").mkdir()
    datos = json.dumps(indice, ensure_ascii=False, separators=(",", ":"))
    (fuera / "wiki" / "indice.js").write_text(f"window.INDICE_WIKI={datos};\n", "utf-8")


def publicar(paginas, indice, entradas):
    for nombre in ("publico", "web"):
        fuera = RAIZ / nombre
        copiar_archivos(fuera, indice)
        for p in paginas:
            html = armar(p)
            (fuera / p["ruta"]).write_text(relativa(html, p["ruta"]) if nombre == "web" else html, "utf-8")
        feed(fuera, entradas)
    fuera = RAIZ / "publico"
    (fuera / "data").mkdir()
    for n in ("distrowatch.json", "releases-niri.json", "releases-xfce.json"): shutil.copy(FUENTE / "datos" / n, fuera / "data" / n)
    mapa(fuera, [canonica(p["ruta"]) for p in paginas if p["ruta"] != "404.html"])


def mapa(fuera, urls):
    ns = 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    (fuera / "sitemap-0.xml").write_text(f"{xml}<urlset {ns}>\n" + "".join(f"<url><loc>{SITIO}{u}</loc></url>\n" for u in urls) + "</urlset>\n", "utf-8")
    (fuera / "sitemap-index.xml").write_text(f"{xml}<sitemapindex {ns}><sitemap><loc>{SITIO}/sitemap-0.xml</loc></sitemap></sitemapindex>\n", "utf-8")
    (fuera / "robots.txt").write_text(f"User-agent: *\nDisallow:\n\nSitemap: {SITIO}/sitemap-index.xml\n", "utf-8")


def feed(fuera, entradas):
    b = f"{SITIO}/blog.html"
    items = "".join(f'<entry><title>{e(x["titulo"])}</title><id>{b}#{x["id"]}</id><link href="{b}#{x["id"]}"/><updated>{x["fecha"]}T00:00:00Z</updated><content type="html">{e(x["html"])}</content></entry>\n' for x in entradas)
    (fuera / "feed.xml").write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom"><title>Blog de ChurrOS</title><id>{b}</id><link href="{b}"/><link rel="self" href="{SITIO}/feed.xml"/><author><name>ChurrOS</name></author><updated>{entradas[0]["fecha"]}T00:00:00Z</updated>
{items}</feed>
''', "utf-8")
