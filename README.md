# diskvarnare

Visar ledigt utrymme på vald disk i Windows och varnar med en ruta när det är mindre än 40 GiB.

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

Exempel på utskrift:

```text
Ledigt diskutrymme: 152.0 GiB (32.0%)
OK: Diskutrymmet underskrider inte gränsen.
```

## Automatisk körning

Kontrollera C: en gång i timmen med Schemaläggaren i Windows:

1. Öppna **Schemaläggaren** och välj **Skapa aktivitet**.
2. **Allmänt:** namnge den `Diskvarnare` och välj **Kör endast när användaren är inloggad**.
3. **Utlösare:** skapa en som upprepas **varje timme** på obestämd tid.
4. **Åtgärder:** välj **Starta ett program** och ange `%USERPROFILE%\.local\bin\diskvarnare.exe`. Lämna argument tomt.
5. **Inställningar:** stoppa aktiviteten om den körs längre än **15 minuter**.

## Avslutningskoder

| Kod | Betydelse |
|---|---|
| 0 | Utrymmet underskrider inte gränsen |
| 1 | Disken finns inte |
| 2 | Felaktiga argument |
| 3 | Utrymmet underskrider gränsen |

## Antaganden

- Rutan syns bara när du är inloggad.
- Ett konsolfönster kan blinka till vid schemalagd körning.
- På batteri kan Schemaläggaren låta bli att starta jobbet.
- Utforskaren i Windows skriver "GB" för den enhet som här kallas GiB.

## Licens

MIT