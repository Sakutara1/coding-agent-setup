---
name: run-checks
description: Spustí kontroly Python projektu (ruff lint, syntaxe, testy) a shrne výsledek. Použij po každé změně kódu a před commitem, nebo když se uživatel ptá, jestli projekt prochází.
argument-hint: "[cesta k projektu]"
allowed-tools: Bash(.claude/skills/run-checks/scripts/check.sh *), Read, Grep
---

# Kontrola projektu

1. Spusť kontrolní skript z kořene projektu:

   ```bash
   .claude/skills/run-checks/scripts/check.sh $ARGUMENTS
   ```

   Skript postupně pustí `ruff check`, kontrolu syntaxe všech `.py` souborů a testy
   (`pytest`, nebo `unittest`, pokud pytest není). Chybějící nástroje přeskočí.
   Podrobnosti jsou přímo ve [scripts/check.sh](scripts/check.sh).

2. Výsledek shrň v této podobě:

   ```
   Lint:    OK / N problémů
   Syntaxe: OK / chyba v <soubor>
   Testy:   X prošlo, Y selhalo
   ```

3. Když něco selže:
   - u každé chyby uveď soubor a řádek a jednou větou příčinu,
   - navrhni opravu, ale **neopravuj ji sám**, dokud o to uživatel nepožádá
     (výjimka: opravuješ právě kód, který jsi sám v tomto kroku napsal),
   - po opravě spusť kontroly znovu.

Nehlas „hotovo“, dokud skript nekončí kódem 0.
