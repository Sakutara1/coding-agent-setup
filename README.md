# Moje nastavení Claude Code

Domácí úkol č. 2 z kurzu **Vibe Coding** (Labaverse).

> Nasdílejte nastavení Vašeho kódovacího agenta, využijte MCP Servery, Skilly, Subagenty. Nepoužívejte plugins ani marketplace.

Toto je moje projektové nastavení kódovacího agenta **Claude Code** pro Python projekty. Všechno je obyčejný soubor v repozitáři: žádné pluginy ani marketplace. Stačí obsah zkopírovat do kořene projektu a Claude Code si ho při spuštění načte.

## Struktura

```
.
├── CLAUDE.md                         # pravidla a postup práce pro agenta
├── .mcp.json                         # MCP servery (4)
└── .claude/
    ├── settings.json                 # oprávnění + hook
    ├── hooks/
    │   └── check_python_syntax.py    # kontrola syntaxe po každé úpravě .py
    ├── skills/                       # skilly (3)
    │   ├── run-checks/
    │   │   ├── SKILL.md
    │   │   └── scripts/check.sh
    │   ├── write-tests/SKILL.md
    │   └── commit-message/SKILL.md
    └── agents/                       # subagenti (3)
        ├── code-reviewer.md
        ├── test-runner.md
        └── docs-researcher.md
```

## Jak do sebe jednotlivé části zapadají

```
                         CLAUDE.md (pravidla, postup práce)
                                      │
                              hlavní agent Claude Code
           ┌──────────────────┬───────┴─────────┬──────────────────┐
   docs-researcher       test-runner       code-reviewer       /commit-message
   (subagent)            (subagent)        (subagent)          (skill, spouští uživatel)
       │                     │                  │                     │
  MCP: context7,        skilly run-checks   MCP: git            MCP: git
       fetch            + write-tests
                        (přednačtené)
```

Typický průběh úkolu podle [CLAUDE.md](CLAUDE.md):
1. Nejasné API knihovny ověří subagent **docs-researcher** přes MCP **Context7**.
2. Agent napíše kód. Po každé úpravě `.py` souboru **hook** zkontroluje syntaxi a případnou chybu vrátí agentovi k opravě.
3. Testy dopíše podle skillu **write-tests** a ověří je skillem **run-checks** (nebo přes subagenta **test-runner**, aby dlouhý výstup testů nezahltil hlavní konverzaci).
4. Před commitem projde změny subagent **code-reviewer**. Commit zprávu navrhne skill **/commit-message**.

## MCP servery ([.mcp.json](.mcp.json))

| Server | Typ | K čemu |
|---|---|---|
| `context7` | HTTP (vzdálený) | Aktuální dokumentace knihoven a API. Agent nemusí hádat podle zastaralé paměti. |
| `github` | HTTP (vzdálený) | Issues, pull requesty a repozitáře na GitHubu. Přihlášení přes token z proměnné prostředí. |
| `git` | stdio (`uvx mcp-server-git`) | Strukturovaný přístup ke gitu aktuálního projektu: status, diff, log. |
| `fetch` | stdio (`uvx mcp-server-fetch`) | Stažení webové stránky (např. dokumentace mimo Context7) jako text nebo markdown. |

Lokální servery běží přes `uvx`, takže nepotřebují Node.js, jen [uv](https://docs.astral.sh/uv/). Tajné údaje v souboru nejsou: GitHub token se dosazuje z proměnné `${GITHUB_PERSONAL_ACCESS_TOKEN}`.

## Skilly ([.claude/skills](.claude/skills))

| Skill | Spouští | Co dělá |
|---|---|---|
| `run-checks` | agent sám i `/run-checks` | Spustí [check.sh](.claude/skills/run-checks/scripts/check.sh) (ruff, syntaxe, pytest/unittest) a shrne výsledek. Ukazuje skill s přibaleným skriptem. |
| `write-tests` | agent sám i `/write-tests` | Konvence pro testy: mockování LLM API, hraniční případy, ověření, že test opravdu selže. |
| `commit-message` | jen uživatel (`/commit-message`) | Návrh commit zprávy ve formátu Conventional Commits. `disable-model-invocation: true`, takže ho agent nespustí sám. |

## Subagenti ([.claude/agents](.claude/agents))

| Subagent | Model | Nástroje | Co dělá |
|---|---|---|---|
| `code-reviewer` | sonnet | čtení + git (MCP) | Review změn před commitem: logika, bezpečnost, práce s LLM API, chybějící testy. Kód neupravuje. |
| `test-runner` | haiku | Bash, čtení | Spustí kontroly a vrátí krátký report. Má **přednačtené skilly** `run-checks` a `write-tests` (pole `skills`). |
| `docs-researcher` | sonnet | čtení + MCP `context7`, `fetch` | Rešerše aktuální dokumentace. Ukazuje subagenta, který smí používat jen vybrané MCP servery. |

Každý subagent má vlastní kontext a omezenou sadu nástrojů. Levnější model (haiku) dostal rutinní práci s testy.

## Oprávnění a hook ([.claude/settings.json](.claude/settings.json))

- **allow**: čtecí příkazy gitu, spouštění testů a kontrolního skriptu, čtecí nástroje MCP serverů (`mcp__context7__*`, `mcp__github__get_*`…).
- **ask**: commit, push, `pip install`, stahování webu a zápisové akce na GitHubu.
- **deny**: čtení a úprava `.env`, `git push --force`, `rm -rf`.
- **hook `PostToolUse`** na `Edit|Write`: [check_python_syntax.py](.claude/hooks/check_python_syntax.py) zkompiluje upravený `.py` soubor v paměti. Při syntaktické chybě skončí kódem 2 a Claude Code chybu hned vrátí agentovi.

## Instalace do projektu

1. Zkopíruj `CLAUDE.md`, `.mcp.json` a složku `.claude/` do kořene svého projektu.
2. Nainstaluj [uv](https://docs.astral.sh/uv/) (kvůli MCP serverům `git` a `fetch`):
   ```bash
   brew install uv
   ```
3. Pro GitHub MCP nastav token (fine-grained PAT z GitHub → Settings → Developer settings):
   ```bash
   export GITHUB_PERSONAL_ACCESS_TOKEN="github_pat_..."
   ```
4. Spusť `claude` v kořeni projektu a schval projektové MCP servery, na které se Claude Code zeptá.

Ověření:

| Příkaz v Claude Code | Co ukáže |
|---|---|
| `/mcp` | stav všech 4 MCP serverů |
| `/agents` | subagenty `code-reviewer`, `test-runner`, `docs-researcher` |
| `/run-checks` | spuštění skillu |
| `/hooks` | nastavený `PostToolUse` hook |

Ukázkové zadání: *„Použij docs-researcher a zjisti, jak v aktuálním Anthropic SDK pro Python definovat nástroj se `strict: true`. Pak to doplň do tools.py, dopiš testy a nech to zkontrolovat code-reviewerem.“*

Nastavení je připravené mimo jiné pro projekt z prvního domácího úkolu: [llm-tool-calling](https://github.com/Sakutara1/llm-tool-calling).
