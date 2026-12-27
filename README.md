# Sitio de ChurrOS

64 páginas estáticas (HTML, CSS y JavaScript), sin servicios externos. La wiki va incluida.

## Qué hay en cada carpeta

| Carpeta | Contenido |
| --- | --- |
| `web/` | El sitio listo para verse en cualquier computador: abre `web/index.html` con doble clic |
| `publico/` | El mismo sitio con las rutas de churroslinux.org, para subirlo al servidor |
| `fuente/` | Los archivos para editar |
| `generador/` | El código en Python que arma las páginas; se ejecuta con `construir.py` |

## Editar

Cambia los archivos de `fuente/` y ejecuta `uv run construir.py`. Hace falta [uv](https://docs.astral.sh/uv/), que descarga solo lo demás. Las carpetas `web/` y `publico/` se borran y se vuelven a crear cada vez: no edites ahí.

| Qué cambiar | Dónde |
| --- | --- |
| Nueva versión de ChurrOS | Al final de `fuente/datos/releases-niri.json` y `releases-xfce.json`, y el tamaño de cada ISO en `tamanos.json` |
| Textos de la portada | `fuente/partes/inicio/`, un archivo por sección |
| Las demás páginas | `fuente/paginas/` |
| Encabezado, pie y metadatos | `fuente/partes/general/` |
| Tarjetas, buscador, gráfico y artículo de la wiki | `fuente/partes/componentes/` |
| Colores y tipografía | Inicio de `fuente/css/base.css` |
| Entrada del blog | Un archivo nuevo en `fuente/blog/`, con nombre `AAAA-MM-DD-nombre.md` |
| Equipo y datos de DistroWatch | `fuente/datos/equipo.json` y `distrowatch.json` |
| Menú y direcciones | `generador/config.py` |
| Wiki | Se edita en GitHub; `./actualizar-wiki.sh` la trae y reconstruye el sitio |

Cada página de `fuente/paginas/` empieza con su título, su descripción y las hojas (`estilos`) y guiones (`guiones`) que usa, así solo carga lo que necesita. `{{> carpeta/nombre}}` inserta un archivo de `fuente/partes/` y `{{nombre}}`, un dato.

### CSS (`fuente/css/`)

`base`, `componentes`, `cabecera`, `pie` e `impresion` van en todas las páginas. El resto se carga donde hace falta: `portada`, `descargas`, `interior`, `prosa`, `equipo`, `grafico`, `blog`, `wiki`, `wiki-indice`, `buscador` y `donar`.

### JavaScript (`fuente/js/`)

| Archivo | Qué hace |
| --- | --- |
| `tema-inicial.js`, `tema.js` | Modo noche |
| `copiar.js`, `compartir.js` | Botones «Copiar» y «Compartir» |
| `grafico.js`, `distrowatch.js` | Gráfico de visitas y dato del momento |
| `wiki-indice.js`, `buscador.js` | Buscador de la wiki |
| `enlaces-viejos.js` | Direcciones de la wiki anterior (`wiki.html?article=…`) |

## Publicar en churroslinux.org

1. Sube el contenido de `publico/` a la raíz del dominio.
2. **Conserva la función `/api/distrowatch`** del sitio actual. La página del equipo la usa para el dato del día; si falta, muestra el último dato guardado.
3. Sirve `404.html`, con código 404, para las direcciones que no existen.

## Pendiente de revisar

- La wiki está escrita para ChurrOS 1.4 y la versión actual es la 1.6.
- Las ISO de las versiones 1.0 y 1.1 respondían 404 el 27 de diciembre de 2026.
- El código QR de PayPal lleva a `paypal.me/jorgeramos123707`. Confirma con el titular que es la cuenta correcta.

## Licencias

Las tipografías Bagel Fat One y Atkinson Hyperlegible Next usan la SIL Open Font License; los textos están en `fuente/estaticos/fonts/`.
