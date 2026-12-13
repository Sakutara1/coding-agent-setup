---
name: commit-message
description: Navrhne commit zprávu ve formátu Conventional Commits podle aktuálních změn v gitu. Použij, když uživatel chce commitnout nebo se ptá na text commitu.
disable-model-invocation: true
allowed-tools: Bash(git status), Bash(git diff *), Bash(git log *), mcp__git__git_status, mcp__git__git_diff_staged, mcp__git__git_diff_unstaged, mcp__git__git_log
---

# Commit zpráva

1. Zjisti, co se změnilo: `git status`, `git diff --staged`
   (když není nic připravené, tak `git diff`) a pro styl `git log --oneline -10`.
2. Navrhni zprávu v tomto tvaru:

   ```
   <typ>(<oblast>): <krátký popis v rozkazovacím způsobu, max 72 znaků>

   <Proč ta změna vznikla a co řeší - 1 až 3 věty.>
   ```

   Typy: `feat` (nová funkce), `fix` (oprava), `docs`, `test`, `refactor`,
   `chore` (údržba, závislosti), `ci`.
   Oblast je volitelná (např. `tools`, `cli`, `tests`).
3. Popis piš česky, typ a oblast anglicky. Jedna zpráva = jedna logická změna.
   Když diff obsahuje víc nesouvisejících změn, navrhni je rozdělit.
4. Zprávu **jen navrhni**. Commit proveď až po potvrzení uživatelem.

## Příklady

```
feat(tools): přidej nástroj pro aktuální datum a čas

Model nezná aktuální čas, proto ho dostane přes nástroj
get_current_datetime s volitelným časovým pásmem.
```

```
fix(calculate): odstraň šum plovoucí čárky ve výsledku
```
