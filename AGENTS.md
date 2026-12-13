# Pokyny pro Codex

Codex tento soubor načte na začátku každé session v tomto projektu.
Je to obdoba `CLAUDE.md` pro Claude Code. Pravidla jsou stejná, liší se jen
způsob volání skillů a subagentů.

## Jazyk a styl

- Se mnou komunikuj česky. Kód, názvy proměnných a identifikátory piš anglicky,
  komentáře a dokumentaci česky.
- Python 3.9+, typové anotace u veřejných funkcí, `from __future__ import annotations`.
- Žádné tajné údaje v kódu: API klíče a tokeny jen přes proměnné prostředí.

## Postup práce

1. Než začneš psát kód, přečti si související soubory a stručně řekni, co uděláš.
2. U nepoužívané nebo nové knihovny nejdřív spusť subagenta `docs-researcher`,
   který ověří aktuální API přes MCP server context7. Nehádej podle paměti.
3. Po každé změně spusť skill `$run-checks`. Hotovo je až ve chvíli,
   kdy kontroly projdou. Dlouhé běhy testů deleguj na subagenta `test-runner`.
4. Novou funkcionalitu pokryj testy podle skillu `$write-tests`.
5. Před commitem nech změnu zkontrolovat subagentem `code-reviewer`.
   Commit zprávu navrhuje skill `$commit-message`, který spouštím já sám.
   Necommituj bez mého potvrzení.

## Příkazy

- Instalace: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`
- Testy: `.venv/bin/python -m pytest -q` (nebo `python -m unittest discover -s tests -t .`)
- Kontroly: `.agents/skills/run-checks/scripts/check.sh`

## Co nedělat

- Neměň soubory `.env*` a nečti je.
- Nepushuj na `main` a nedělej `git push --force` bez mého výslovného souhlasu.
- Neinstaluj nové závislosti bez zeptání.
