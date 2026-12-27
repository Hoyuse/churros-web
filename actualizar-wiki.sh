#!/usr/bin/env bash
# Trae los artículos de la wiki de GitHub a fuente/wiki y reconstruye el sitio.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
git clone -q --depth 1 https://github.com/ChurrOS-GNU-Linux/ChurrOS.wiki.git "$tmp/wiki"
rm -f fuente/wiki/*.md
cp "$tmp"/wiki/*.md fuente/wiki/
uv run construir.py
