# diskvarnare

Visar ledigt utrymme på vald disk i Windows (C: som standard) och varnar när det är mindre än 40 GiB.

## Installation

Kräver [uv](https://docs.astral.sh/uv/).

```powershell
git clone https://github.com/w7ll3j/diskvarnare.git
cd diskvarnare
uv tool install .
```

## Användning

```powershell
diskvarnare      # kontrollerar C:
diskvarnare D    # kontrollerar D:
```

Ange bara bokstaven, utan kolon.

## Avslutningskoder

| Kod | Betydelse |
|---|---|
| 0 | Utrymmet underskrider inte gränsen |
| 1 | Disken finns inte |
| 2 | Felaktiga argument |
| 3 | Utrymmet underskrider gränsen |

## Antaganden

- Utforskaren i Windows skriver "GB" för den enhet som här kallas GiB.

## Licens

MIT