#!/usr/bin/env python3
"""PreToolUse hook pro Codex: zablokuje nebezpečné příkazy v shellu.

Codex pošle na stdin JSON s `tool_name` a `tool_input` (u shellu je příkaz
v `tool_input.command`). Když příkaz odpovídá některému pravidlu, hook skončí
kódem 2 a důvod napíše na stderr - Codex příkaz nespustí a důvod ukáže agentovi.
"""

import json
import re
import sys

RULES = [
    (r"\bgit\s+push\b.*(\s--force\b|\s-f\b|\s--force-with-lease\b)", "Force push je zakázaný. Požádej uživatele."),
    (r"\brm\s+(-[a-zA-Z]*r[a-zA-Z]*f|-[a-zA-Z]*f[a-zA-Z]*r)\b", "rm -rf je zakázaný. Smaž konkrétní soubory, nebo se zeptej."),
    (r"(^|[\s/'\"=<])\.env(\.[\w.-]+)?($|[\s'\";|&>])", "Soubory .env obsahují tajné údaje, nečti je ani neměň."),
]


def command_text(tool_input) -> str:
    if isinstance(tool_input, dict):
        cmd = tool_input.get("command", "")
    else:
        cmd = tool_input
    if isinstance(cmd, list):
        cmd = " ".join(str(part) for part in cmd)
    return str(cmd or "")


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    command = command_text(event.get("tool_input"))
    for pattern, reason in RULES:
        if re.search(pattern, command):
            print(f"Zablokováno hookem: {reason}\nPříkaz: {command}", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
