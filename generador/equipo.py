"""Lista del equipo, desde fuente/datos/equipo.json."""
from .utiles import e, leer_json


def lista():
    r = []
    for p in leer_json("equipo.json"):
        img = f'<img src="/img/equipo/{p["foto"]}" width="320" height="320" loading="lazy" alt="">' if p.get("foto") else f'<span aria-hidden="true">{e(p["nombre"][0])}</span>'
        r.append(f'<li>{img}<h3>{e(p["nombre"])}</h3><p>{e(p["rol"])}</p></li>')
    return "".join(r)
