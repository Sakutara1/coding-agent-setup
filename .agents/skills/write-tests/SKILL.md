---
name: write-tests
description: Postup a konvence pro psaní testů v Python projektu (pytest/unittest, mockování LLM API, hraniční případy). Použij, když píšeš nebo doplňuješ testy k nové či změněné funkcionalitě. Nepoužívej jen pro spuštění existujících testů (na to je run-checks).
---

# Psaní testů

Cíl: testy, které ověřují chování, běží rychle, offline a bez API klíčů.

## Postup

1. Přečti testovaný kód a existující testy ve složce `tests/`.
   Drž se frameworku, který projekt už používá (pytest, nebo `unittest`).
2. Sepiš si případy, které je potřeba pokrýt:
   - běžný úspěšný průběh,
   - hraniční hodnoty (prázdný vstup, 0, velmi velká čísla, unicode),
   - chybové stavy (výjimky, neplatný vstup),
   - bezpečnost, pokud kód zpracovává vstup od uživatele nebo LLM.
3. Napiš testy, spusť je skillem `$run-checks` a ověř, že nový test
   opravdu selže, když chování rozbiješ (krátce vrať změnu a pak zase zpět).

## Konvence

- Soubor `tests/test_<modul>.py`, jeden test = jedno chování,
  název `test_<co>_<za_jakých_podmínek>`.
- Externí služby (LLM API, HTTP, GitHub) vždy mockuj. U LLM API podstrč
  falešného klienta, který vrací předem připravené odpovědi a ukládá si
  odeslané požadavky. Pak testuj, co se posílá do API, ne jen co se vrací.
- Žádné `sleep`, žádný přístup k síti, žádné závislosti na pořadí testů.
- Čísla s plovoucí čárkou porovnávej přes `assertAlmostEqual` / `pytest.approx`.

## Příklad falešného LLM klienta

```python
from types import SimpleNamespace as NS

class FakeClient:
    def __init__(self, responses):
        self._responses = list(responses)
        self.requests = []
        self.messages = NS(create=self._create)

    def _create(self, **kwargs):
        self.requests.append(kwargs)
        return self._responses.pop(0)
```
