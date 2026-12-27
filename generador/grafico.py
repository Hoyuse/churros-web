"""Gráfico de visitas en DistroWatch, desde fuente/datos/distrowatch.json."""
import json
from datetime import date

from .utiles import MESES, componente, fecha, fecha_corta, leer_json

TOPES = (20, 40, 60, 80, 100, 150, 200, 300, 400, 600, 800, 1000, 2000, 5000)


def figura():
    h = leer_json("distrowatch.json")["history"]
    dias = [date.fromisoformat(x["date"]) for x in h]
    a, z = dias[0], dias[-1]
    total = max(1, (z - a).days)
    maximo = max(x["pageHitsPerDay"] for x in h)
    tope = next(t for t in TOPES if t >= maximo)
    pts = [(round(100 * (d - a).days / total, 2), round(100 - 100 * x["pageHitsPerDay"] / tope, 2)) for d, x in zip(dias, h)]
    ejes = "".join(f'<span class="ty" style="top:{100 - 50 * i}%">{tope * i // 2}</span>' for i in range(3))
    meses, d = [], date(a.year + (a.month == 12), a.month % 12 + 1, 1)
    while d <= z:
        meses.append(f'<span class="tx" style="left:{100 * (d - a).days / total:.2f}%">{MESES[d.month - 1]}</span>')
        d = date(d.year + (d.month == 12), d.month % 12 + 1, 1)
    datos = [{"f": fecha(x["date"]), "v": x["pageHitsPerDay"], "p": x["popularityRank"], "x": p[0], "y": p[1]} for x, p in zip(h, pts)]
    filas = "".join(f'<tr><th scope="row">{fecha_corta(x["date"])}</th><td>{x["pageHitsPerDay"]}</td><td>{x["popularityRank"]}</td></tr>' for x in reversed(h))
    return componente("grafico", puesto=h[-1]["popularityRank"], visitas=h[-1]["pageHitsPerDay"], fecha=fecha(h[-1]["date"]),
                      visitas_inicio=h[0]["pageHitsPerDay"], fecha_inicio=fecha(h[0]["date"]),
                      linea=" ".join(f"{x},{y}" for x, y in pts), ultimo_x=pts[-1][0], ultimo_y=pts[-1][1],
                      ejes=ejes, meses="".join(meses), filas=filas,
                      datos=json.dumps(datos, ensure_ascii=False).replace("<", "\\u003c"))
