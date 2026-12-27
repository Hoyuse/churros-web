"""Wiki: un archivo por artículo en fuente/wiki/ (los trae actualizar-wiki.sh). El orden sale de _Sidebar.md."""
import json, re
from urllib.parse import unquote

from .config import FUENTE, REPO, SITIO
from .utiles import componente, e, md, slug, texto_plano

ARTS, CAPS = {}, []


def cargar():
    for p in sorted((FUENTE / "wiki").glob("*.md")):
        if p.stem in ("Home", "_Sidebar", "_Footer"): continue
        t = p.read_text("utf-8")
        m = re.match(r"\s*<!--\s*churros-wiki:\s*(\{.*?\})\s*-->", t, re.S)
        meta = json.loads(m[1]) if m else {}
        t = t[m.end():] if m else t
        h1 = re.search(r"^# (.+)$", t, re.M)
        ARTS[p.stem] = {"titulo": h1[1].strip() if h1 else p.stem.replace("-", " "), "meta": meta, "md": t.replace(h1[0], "", 1).strip() if h1 else t}
    for l in (FUENTE / "wiki" / "_Sidebar.md").read_text("utf-8").splitlines():
        if l.startswith("## "): CAPS.append((l[3:].strip(), []))
        elif (m := re.match(r"- \[(.+?)\]\((.+?)\)", l)) and m[2] in ARTS:
            CAPS[-1][1].append(m[2])
            ARTS[m[2]]["corto"] = m[1]
    faltan = set(ARTS) - {s for _, l in CAPS for s in l}
    if faltan: CAPS.append(("Otros artículos", sorted(faltan)))


cargar()
POR_TITULO = {slug(v["titulo"]): k for k, v in ARTS.items()} | {slug(v.get("corto", k)): k for k, v in ARTS.items()} | {slug(k): k for k in ARTS}


def nombre(s): return e(ARTS[s].get("corto") or ARTS[s]["titulo"])


def enlace(m):
    """Los enlaces a la wiki de GitHub o al sitio pasan a ser internos."""
    u, _, ancla = m[1].partition("#")
    ancla = f"#{ancla}" if ancla else ""
    limpio = unquote(re.sub(r"^https://github\.com/ChurrOS-GNU-Linux/ChurrOS/wiki/?", "", u))
    if limpio in ARTS: return f'href="/wiki/{limpio}.html{ancla}"'
    if limpio == "Home" or (u.startswith("https://github.com") and not limpio): return 'href="/wiki.html"'
    if u.startswith(SITIO): return f'href="{u.removeprefix(SITIO) or "/"}{ancla}"'
    return m[0]


def menu(actual):
    r = []
    for cap, l in CAPS:
        items = "".join(f'<li><a href="/wiki/{s}.html"{" aria-current=page" if s == actual else ""}>{nombre(s)}</a></li>' for s in l)
        r.append(f'<details{" open" if actual in l else ""}><summary>{e(cap)}</summary><ul>{items}</ul></details>')
    return "".join(r)


def capitulos():
    return "".join(f'<section><h2 id="{slug(c)}">{e(c)}</h2><ul>' + "".join(f'<li><a href="/wiki/{s}.html">{nombre(s)}</a></li>' for s in l) + "</ul></section>" for c, l in CAPS)


def articulo(s):
    a = ARTS[s]
    cap = next(c for c, l in CAPS if s in l)
    plano = [x for _, l in CAPS for x in l]
    sig = [POR_TITULO[slug(t)] for t in a["meta"].get("next", []) if slug(t) in POR_TITULO] or plano[plano.index(s) + 1:][:1]
    sig = "".join(f'<li><a href="/wiki/{x}.html">{e(ARTS[x]["titulo"])}</a></li>' for x in sig)
    lectura = f'<p class="dato">Nivel {e(a["meta"]["level"].lower())}, {int(a["meta"]["minutes"])} minutos de lectura</p>' if {"level", "minutes"} <= a["meta"].keys() else ""
    return componente("articulo-wiki", indice=menu(s), capitulo_id=slug(cap), capitulo=e(cap), titulo=e(a["titulo"]), lectura=lectura,
                      texto=re.sub(r'href="([^"]+)"', enlace, md(a["md"])), siguientes=f"<h2>Sigue con</h2><ul>{sig}</ul>" if sig else "",
                      editar=f"{REPO}/wiki/{s}/_edit")


def paginas():
    r = []
    for s, a in ARTS.items():
        resumen = texto_plano(md(a["md"]))[:155].rsplit(" ", 1)[0] + "…"
        r.append({"ruta": f"wiki/{s}.html", "titulo": f'{a["titulo"]} | Wiki de ChurrOS', "descripcion": resumen, "cuerpo": articulo(s),
                  "estilos": ["prosa", "wiki"], "guiones": ["copiar"]})
    return r


def indice_busqueda():
    r = []
    for s, a in ARTS.items():
        h = md(a["md"])
        r.append({"u": f"wiki/{s}.html", "t": a["titulo"], "h": " ".join(texto_plano(x) for x in re.findall(r"<h[23][^>]*>(.*?)</h", h)), "x": texto_plano(h)})
    return r


def valores(): return {"buscador": componente("buscador"), "capitulos": capitulos(), "n_articulos": len(ARTS)}
