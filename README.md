# Moje nastavení kódovacích agentů: Claude Code a Codex

Domácí úkol č. 2 z kurzu **Vibe Coding** (Labaverse).

> Nasdílejte nastavení Vašeho kódovacího agenta, využijte MCP Servery, Skilly, Subagenty. Nepoužívejte plugins ani marketplace.
> Kódovací agenti: Codex, Claude Code.

V repozitáři je projektové nastavení pro **oba agenty**, **Claude Code** i **Codex**. Oba mají stejné MCP servery, skilly a subagenty se stejnými pravidly práce. Liší se jen formát a umístění souborů. Všechno jsou obyčejné soubory v repozitáři: žádné pluginy ani marketplace. Stačí obsah zkopírovat do kořene Python projektu a agent si ho při spuštění načte.

## Struktura

```
.
├── CLAUDE.md                          # Claude Code: pravidla a postup práce
├── AGENTS.md                          # Codex: pravidla a postup práce
├── .mcp.json                          # Claude Code: MCP servery
├── .claude/                           # Claude Code
│   ├── settings.json                  #   oprávnění + PostToolUse hook
│   ├── hooks/check_python_syntax.py   #   kontrola syntaxe po úpravě .py
│   ├── skills/                        #   skilly
│   │   ├── run-checks/{SKILL.md, scripts/check.sh}
│   │   ├── write-tests/SKILL.md
│   │   └── commit-message/SKILL.md
│   └── agents/                        #   subagenti (Markdown + YAML)
│       ├── code-reviewer.md
│       ├── test-runner.md
│       └── docs-researcher.md
├── .codex/                            # Codex
│   ├── config.toml                    #   MCP servery, sandbox, PreToolUse hook
│   ├── hooks/block_dangerous_commands.py
│   └── agents/                        #   subagenti (TOML)
│       ├── code-reviewer.toml
│       ├── test-runner.toml
│       └── docs-researcher.toml
└── .agents/skills/                    # Codex: skilly
    ├── run-checks/{SKILL.md, scripts/check.sh → společný skript}
    ├── write-tests/SKILL.md
    └── commit-message/{SKILL.md, agents/openai.yaml}
```

## Stejné nastavení, dva formáty

| | Claude Code | Codex |
|---|---|---|
| Pravidla projektu | [CLAUDE.md](CLAUDE.md) | [AGENTS.md](AGENTS.md) |
| MCP servery | [.mcp.json](.mcp.json) (JSON) | [.codex/config.toml](.codex/config.toml) (`[mcp_servers.*]`) |
| Skilly | `.claude/skills/<název>/SKILL.md` | `.agents/skills/<název>/SKILL.md` |
| Ruční spuštění skillu | `/run-checks` | `$run-checks` |
| Skill jen na pokyn uživatele | `disable-model-invocation: true` | `agents/openai.yaml` → `allow_implicit_invocation: false` |
| Subagenti | `.claude/agents/*.md` (YAML hlavička) | `.codex/agents/*.toml` |
| Model subagenta | `model: sonnet` / `haiku` | `model_reasoning_effort = "high"` / `"low"` |
| Omezení nástrojů subagenta | pole `tools` (i jednotlivé MCP servery) | nejde, dědí nástroje a sandbox od hlavního agenta |
| Oprávnění | `permissions` allow/ask/deny v [settings.json](.claude/settings.json) | `approval_policy` + `sandbox_mode` v [config.toml](.codex/config.toml) |
| Hook | `PostToolUse`: kontrola syntaxe po úpravě `.py` | `PreToolUse`: blokace nebezpečných příkazů v shellu |

## Jak do sebe jednotlivé části zapadají

```
                 CLAUDE.md / AGENTS.md (pravidla, postup práce)
                                    │
                    hlavní agent (Claude Code / Codex)
        ┌──────────────────┬────────┴─────────┬─────────────────────┐
  docs-researcher     test-runner       code-reviewer        commit-message
  (subagent)          (subagent)        (subagent)           (skill, spouští uživatel)
       │                   │                 │                      │
  MCP: context7,      skilly run-checks  MCP: git              MCP: git
       fetch          + write-tests
```

Typický průběh úkolu:
1. Nejasné API knihovny ověří subagent **docs-researcher** přes MCP **Context7**.
2. Agent napíše kód. Hooky hlídají chyby: v Claude Code se po každé úpravě `.py` zkontroluje syntaxe, v Codexu se před spuštěním zablokují nebezpečné příkazy.
3. Testy dopíše podle skillu **write-tests** a ověří je skillem **run-checks**, nebo přes subagenta **test-runner**, aby dlouhý výstup testů nezahltil hlavní konverzaci.
4. Před commitem projde změny subagent **code-reviewer**. Commit zprávu navrhne skill **commit-message**.

## MCP servery

| Server | Typ | K čemu |
|---|---|---|
| `context7` | HTTP (vzdálený) | Aktuální dokumentace knihoven a API. Agent nemusí hádat podle zastaralé paměti. |
| `github` | HTTP (vzdálený) | Issues, pull requesty a repozitáře na GitHubu. Token z proměnné `GITHUB_PERSONAL_ACCESS_TOKEN`. |
| `git` | stdio (`uvx mcp-server-git`) | Strukturovaný přístup ke gitu: status, diff, log. |
| `fetch` | stdio (`uvx mcp-server-fetch`) | Stažení webové stránky (např. dokumentace mimo Context7) jako text nebo markdown. |

Lokální servery běží přes `uvx`, takže nepotřebují Node.js, jen [uv](https://docs.astral.sh/uv/). V souborech nejsou žádné tajné údaje.

## Skilly

| Skill | Co dělá |
|---|---|
| `run-checks` | Spustí [check.sh](.claude/skills/run-checks/scripts/check.sh) (ruff, syntaxe, pytest/unittest) a shrne výsledek. Ukazuje skill s přibaleným skriptem. Skript je jeden, Codex na něj odkazuje symlinkem. |
| `write-tests` | Konvence pro testy: mockování LLM API, hraniční případy, ověření, že test opravdu selže. |
| `commit-message` | Návrh commit zprávy ve formátu Conventional Commits. Agent ho sám nespustí, jen na pokyn uživatele. |

## Subagenti

| Subagent | Claude Code | Codex | Co dělá |
|---|---|---|---|
| `code-reviewer` | sonnet, čtení + git (MCP) | vyšší náročnost uvažování | Review změn před commitem: logika, bezpečnost, práce s LLM API, chybějící testy. Kód neupravuje. |
| `test-runner` | haiku, **přednačtené skilly** `run-checks` a `write-tests` | nízká náročnost, skilly volá přes `$run-checks` | Spustí kontroly a vrátí krátký report. |
| `docs-researcher` | sonnet, jen MCP `context7` a `fetch` | střední náročnost | Rešerše aktuální dokumentace. |

Každý subagent má vlastní kontext, takže hlavní konverzace zůstává přehledná. Rutinní práce s testy běží na levnějším modelu nebo s nižší náročností.

## Oprávnění a hooky

**Claude Code** ([.claude/settings.json](.claude/settings.json)):
- **allow**: čtecí příkazy gitu, spouštění testů a kontrolního skriptu, čtecí nástroje MCP serverů.
- **ask**: commit, push, `pip install`, stahování webu a zápisové akce na GitHubu.
- **deny**: čtení a úprava `.env`, `git push --force`, `rm -rf`.
- **hook `PostToolUse`** na `Edit|Write`: [check_python_syntax.py](.claude/hooks/check_python_syntax.py) zkompiluje upravený `.py` soubor v paměti a syntaktickou chybu hned vrátí agentovi.

**Codex** ([.codex/config.toml](.codex/config.toml)):
- `sandbox_mode = "workspace-write"` (zápis jen do projektu, bez sítě) a `approval_policy = "on-request"`.
- **hook `PreToolUse`** na `Bash`: [block_dangerous_commands.py](.codex/hooks/block_dangerous_commands.py) zablokuje `git push --force`, `rm -rf` a práci se soubory `.env`.

## Instalace do projektu

1. Zkopíruj do kořene projektu soubory pro svého agenta:
   - Claude Code: `CLAUDE.md`, `.mcp.json`, `.claude/`
   - Codex: `AGENTS.md`, `.codex/`, `.agents/`, a kvůli společnému skriptu i `.claude/skills/run-checks/scripts/check.sh`
2. Nainstaluj [uv](https://docs.astral.sh/uv/) (kvůli MCP serverům `git` a `fetch`):
   ```bash
   brew install uv
   ```
3. Pro GitHub MCP nastav token (fine-grained PAT z GitHub → Settings → Developer settings):
   ```bash
   export GITHUB_PERSONAL_ACCESS_TOKEN="github_pat_..."
   ```
4. Spusť agenta v kořeni projektu:
   - **Claude Code**: `claude`, potvrď důvěryhodnost složky (bez ní Claude Code ignoruje pravidla `allow` ze `settings.json`) a schval projektové MCP servery, na které se zeptá.
   - **Codex**: `codex`, pak označ projekt jako důvěryhodný (Codex načte `.codex/config.toml` jen v důvěryhodném projektu) a v `/hooks` schval hook.

Ověření:

| Claude Code | Codex | Co ukáže |
|---|---|---|
| `/mcp` | `/mcp` nebo `codex mcp list` | stav 4 MCP serverů |
| `/agents` | `/subagents` | subagenty |
| `/` (skilly v nabídce příkazů) | `/skills` | skilly |
| `/hooks` | `/hooks` | nastavený hook |
| | `/debug-config` | odkud se konfigurace načetla |

Když server `github` hlásí chybu připojení (v Claude Code např. „Authorization header is badly formatted“), chybí proměnná `GITHUB_PERSONAL_ACCESS_TOKEN`. Ostatní servery fungují i bez ní.

### Otestováno (13. 12. 2026)

| | Claude Code 2.1.345 | Codex CLI 0.154 |
|---|---|---|
| MCP `context7` (`resolve-library-id`) | ✅ | ✅ |
| MCP `git` (`git_log`) | ✅ | ✅ |
| Načtení subagentů (3) | ✅ | ✅ |
| Načtení skillů (`commit-message` se sám nenabízí) | ✅ | ✅ |
| Načtení `CLAUDE.md` / `AGENTS.md` | ✅ | ✅ |
| Hook | ✅ `PostToolUse` vrátil syntaktickou chybu agentovi | hook nutno schválit v `/hooks`, nespouštěno |

Ukázkové zadání (funguje v obou agentech): *„Použij docs-researcher a zjisti, jak v aktuálním Anthropic SDK pro Python definovat nástroj se `strict: true`. Pak to doplň do tools.py, dopiš testy a nech to zkontrolovat code-reviewerem.“*

Nastavení je připravené mimo jiné pro projekt z prvního domácího úkolu: [llm-tool-calling](https://github.com/Sakutara1/llm-tool-calling).
