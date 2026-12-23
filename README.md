# diskvarnare

Kontrollerar en vald disk eller alla diskar i Windows och varnar med en ruta när mindre än 5 % är ledigt.

## Installation

Kräver [uv](https://docs.astral.sh/uv/).

```powershell
git clone https://github.com/w7ll3j/diskvarnare.git
cd diskvarnare
uv tool install .
```

## Användning

```powershell
diskvarnare      # kontrollerar alla diskar
diskvarnare D    # kontrollerar bara D:
```

Exempel på utskrift:

```text
Ledigt diskutrymme i C: 152.0 GiB (32.0%)
OK: Diskutrymmet underskrider inte gränsen (5.0%).
Ledigt diskutrymme i D: 20.0 GiB (2.1%)
VARNING: Diskutrymmet underskrider gränsen (5.0%). Kontrollera och rensa.
```

## Automatisk körning

Kontrollera alla diskar en gång i timmen med Schemaläggaren i Windows:

1. Öppna **Schemaläggaren** och välj **Skapa aktivitet**.
2. **Allmänt:** namnge den `Diskvarnare` och välj **Kör endast när användaren är inloggad**.
3. **Utlösare:** skapa en som upprepas **varje timme** på obestämd tid.
4. **Åtgärder:** välj **Starta ett program** och ange `%USERPROFILE%\.local\bin\diskvarnare.exe`. Lämna argument tomt.
5. **Inställningar:** stoppa aktiviteten om den körs längre än **15 minuter**.

## Avslutningskoder

| Kod | Betydelse |
|---|---|
| 0 | Ingen disk underskrider gränsen |
| 1 | Den valda disken finns inte |
| 2 | Felaktiga argument |
| 3 | Minst en disk underskrider gränsen |
| 4 | Minst en disk kunde inte läsas |

Om en disk underskrider gränsen och en annan inte kan läsas blir koden 3.

## Antaganden

- Nästa disk kontrolleras först när varningsrutan har stängts.
- Ett konsolfönster kan blinka till vid schemalagd körning.
- På batteri kan Schemaläggaren låta bli att starta jobbet.
- Utforskaren i Windows skriver "GB" för den enhet som här kallas GiB.

## Licens

MIT