"""Entradas del blog: un archivo por entrada, fuente/blog/AAAA-MM-DD-nombre.md"""
from .config import FUENTE
from .utiles import e, fecha, md

ENTRADAS = []
for p in sorted((FUENTE / "blog").glob("*.md"), reverse=True):
    titulo, cuerpo = p.read_text("utf-8").removeprefix("# ").split("\n", 1)
    ENTRADAS.append({"fecha": p.stem[:10], "id": p.stem[11:], "titulo": titulo.strip(), "html": md(cuerpo.strip())})


def valores():
    return {"blog": "".join(f'<article id="{x["id"]}"><time datetime="{x["fecha"]}">{fecha(x["fecha"])}</time><div><h2><a href="#{x["id"]}">{e(x["titulo"])}</a></h2>{x["html"]}</div></article>' for x in ENTRADAS)}
