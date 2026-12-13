---
name: run-checks
description: Spustí kontroly Python projektu (ruff lint, syntaxe, testy) a shrne výsledek. Použij po každé změně kódu a před commitem, nebo když se uživatel ptá, jestli projekt prochází. Nepoužívej pro psaní nových testů (na to je write-tests).
---

# Kontrola projektu

1. Z kořene projektu spusť kontrolní skript:

   ```bash
   .agents/skills/run-checks/scripts/check.sh
   ```

   Volitelně s cestou k projektu jako prvním argumentem. Skript postupně pustí
   `ruff check`, kontrolu syntaxe všech `.py` souborů a testy (`pytest`, nebo
   `unittest`). Chybějící nástroje přeskočí. Skript je společný s nastavením
   pro Claude Code (`scripts/check.sh` je odkaz na `.claude/skills/run-checks/scripts/check.sh`).

2. Výsledek shrň takto:

   ```
   Lint:    OK / N problémů
   Syntaxe: OK / chyba v <soubor>
   Testy:   X prošlo, Y selhalo
   ```

3. Když něco selže:
   - u každé chyby uveď soubor a řádek a jednou větou příčinu,
   - navrhni opravu, ale neopravuj ji sám, dokud o to uživatel nepožádá
     (výjimka: kód, který jsi sám napsal v tomto kroku),
   - po opravě spusť kontroly znovu.

Nehlas „hotovo“, dokud skript nekončí kódem 0.
