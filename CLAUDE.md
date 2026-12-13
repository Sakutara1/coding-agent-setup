# Pokyny pro Claude Code

Tento soubor Claude Code načte na začátku každé session v tomto projektu.
Platí pro Python projekty, ve kterých tohle nastavení používám.

## Jazyk a styl

- Se mnou komunikuj česky. Kód, názvy proměnných a identifikátory piš anglicky,
  komentáře a dokumentaci česky.
- Python 3.9+, typové anotace u veřejných funkcí, `from __future__ import annotations`.
- Žádné tajné údaje v kódu: API klíče a tokeny jen přes proměnné prostředí.

## Postup práce

1. Než začneš psát kód, přečti si související soubory a stručně řekni, co uděláš.
2. U nepoužívané nebo nové knihovny si nejdřív ověř aktuální API přes subagenta
   `docs-researcher` (používá MCP server Context7). Nehádej podle paměti.
3. Po každé změně spusť skill `/run-checks`. Hotovo je až ve chvíli, kdy kontroly projdou.
4. Novou funkcionalitu pokryj testy podle skillu `/write-tests`.
5. Před commitem nech změnu zkontrolovat subagentem `code-reviewer`.
   Commit zprávu navrhuje skill `/commit-message`, který spouštím já sám.
   Necommituj bez mého potvrzení.

## Příkazy

- Instalace: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`
- Testy: `.venv/bin/python -m pytest -q` (nebo `python -m unittest discover -s tests -t .`)
- Kontroly: `.claude/skills/run-checks/scripts/check.sh`

## Co nedělat

- Neměň soubory `.env*` a nečti je.
- Nepushuj na `main` a nedělej `git push --force` bez mého výslovného souhlasu.
- Neinstaluj nové závislosti bez zeptání.
