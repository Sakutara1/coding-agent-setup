#!/usr/bin/env python3
"""PostToolUse hook: po každé úpravě .py souboru zkontroluje jeho syntaxi.

Claude Code pošle hooku na stdin JSON s popisem právě provedeného nástroje
(mj. `tool_input.file_path`). Když soubor obsahuje syntaktickou chybu, hook
skončí kódem 2 - Claude Code pak chybu ze stderr ukáže modelu a ten ji
hned opraví.
"""

import json
import sys


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0  # neznámý vstup - nic nekontrolujeme, práci neblokujeme

    path = (event.get("tool_input") or {}).get("file_path") or ""
    if not path.endswith(".py"):
        return 0

    try:
        with open(path, "rb") as fh:
            source = fh.read()
    except OSError:
        return 0  # soubor mezitím zmizel apod.

    try:
        # Jen kompilace v paměti - nevytváří __pycache__ ani nic nespouští.
        compile(source, path, "exec")
    except SyntaxError as exc:
        print(f"Syntaktická chyba v {path}, řádek {exc.lineno}: {exc.msg}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
