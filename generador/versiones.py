"""Descargas: ediciones, comprobación y versiones anteriores.

Nueva versión de ChurrOS: añade su entrada al final de fuente/datos/releases-niri.json
y releases-xfce.json, y el tamaño de cada ISO en tamanos.json. El resto se actualiza solo.
"""
import sys

from .config import CLAVE_MINISIGN, DESCARGAS
from .utiles import componente, e, fecha, fecha_corta, leer_json

VERS = {"niri": leer_json("releases-niri.json"), "xfce": leer_json("releases-xfce.json")}
TAM = leer_json("tamanos.json")
V = VERS["niri"][-1]["version"]
ISO = {k: v[-1]["url"]["ISO"] for k, v in VERS.items()}
if VERS["xfce"][-1]["version"] != V: sys.exit("ERROR: Niri y XFCE no terminan en la misma versión")
for u in ISO.values():
    if u not in TAM: sys.exit(f"ERROR: falta el tamaño de {u} en tamanos.json")

EDICIONES = [
    dict(clave="xfce", nombre="XFCE", imagen="xfce.webp", ancho=940, alto=476,
         alt="Escritorio XFCE de ChurrOS con un panel y una terminal abierta",
         texto="El escritorio de toda la vida: panel, menú de aplicaciones y ventanas que mueves con el ratón. Te va a resultar familiar si vienes de Windows."),
    dict(clave="niri", nombre="Niri", imagen="niri.webp", ancho=1280, alto=720,
         alt="Escritorio Niri de ChurrOS con una terminal a pantalla completa",
         texto="Las ventanas se acomodan solas en columnas y te mueves entre ellas con el teclado. Funciona sobre Wayland y es para quien no quiere soltar las teclas."),
]


def tam(u): return f"{TAM[u] / 1e9:.2f} GB".replace(".", ",")
def orden(c): return componente("orden", comando=e(c))


def ediciones():
    return '<div class="ediciones">' + "".join(componente("edicion", iso=ISO[d["clave"]], tamano=tam(ISO[d["clave"]]), **d) for d in EDICIONES) + "</div>"


def verificar():
    return componente("verificar", descargas=DESCARGAS, version=V,
                      orden_sumas=orden(f"sha256sum -c SHA256SUMS-{V} --ignore-missing"),
                      orden_windows=orden(f"Get-FileHash ChurrOS-{V}-*.iso -Algorithm SHA256"),
                      orden_firma=orden(f"minisign -Vm SHA256SUMS-{V} -P {CLAVE_MINISIGN}"))


def anteriores():
    """Filas de la tabla. Solo salen las descargas con tamaño conocido, es decir, las que existen."""
    filas = {}
    for ed, lista in VERS.items():
        for r in lista[:-1]:
            u, t = r["url"]["ISO"], r["url"].get("torrent")
            f = filas.setdefault(r["version"], {"fecha": r["date"]})
            nota = f'<span class="oculto"> {ed} {e(r["version"])}</span>'
            if u in TAM: f[ed] = f'<a href="{e(u)}">ISO{nota}</a> <span>{tam(u)}</span>'
            elif t and t in TAM: f[ed] = f'<a href="{e(t)}">Torrent{nota}</a>'
    con_descarga = sorted((v for v in filas if len(filas[v]) > 1), key=lambda v: [int(n) for n in v.split(".")], reverse=True)
    no = "No disponible"
    return "".join(f'<tr><th scope="row">{e(v)}</th><td>{fecha_corta(filas[v]["fecha"])}</td><td>{filas[v].get("niri", no)}</td><td>{filas[v].get("xfce", no)}</td></tr>' for v in con_descarga)


def valores():
    return {"version": V, "fecha_version": fecha(VERS["niri"][-1]["date"]), "ediciones": ediciones(),
            "requisitos": componente("requisitos"), "verificar": verificar(), "anteriores": anteriores()}
