#!/usr/bin/env bash
# Spustí kontroly Python projektu: lint (ruff), syntaxi a testy.
# Použití: check.sh [cesta k projektu]   (výchozí: aktuální adresář)
#
# Nástroje, které nejsou nainstalované, přeskočí a napíše to - skript tedy
# funguje i v projektu bez ruffu nebo pytestu.

set -u
cd "${1:-.}" || exit 2

status=0
section() { printf '\n=== %s ===\n' "$1"; }

# Python z virtuálního prostředí projektu, pokud existuje.
if [ -x ".venv/bin/python" ]; then
  PY=".venv/bin/python"
else
  PY="python3"
fi

section "Lint (ruff)"
if command -v ruff >/dev/null 2>&1; then
  ruff check . || status=1
elif command -v uvx >/dev/null 2>&1; then
  uvx --quiet ruff check . || status=1
else
  echo "ruff ani uvx nejsou nainstalované - přeskakuji."
fi

section "Syntaxe (py_compile)"
list_py() {
  if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    git ls-files -z -- '*.py'
  else
    find . -name '*.py' -not -path './.venv/*' -print0
  fi
}
if [ -n "$(list_py | tr -d '\0')" ]; then
  list_py | xargs -0 "$PY" -m py_compile && echo "OK" || status=1
else
  echo "Žádné .py soubory."
fi

section "Testy"
if "$PY" -c "import pytest" >/dev/null 2>&1; then
  "$PY" -m pytest -q || status=1
elif [ -d tests ]; then
  "$PY" -m unittest discover -s tests -t . || status=1
else
  echo "Žádné testy nenalezeny."
fi

section "Výsledek"
if [ "$status" -eq 0 ]; then echo "Všechny kontroly prošly."; else echo "Některá kontrola selhala."; fi
exit "$status"
