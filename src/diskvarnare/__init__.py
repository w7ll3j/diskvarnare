"""Visar ledigt utrymme på vald disk i Windows (C: som standard).

Varnar när utrymmet underskrider gränsen GRANS_GIB.
"""

import argparse
import shutil
import sys

GRANS_GIB: int = 40


def main() -> None:
    """Kontrollera ledigt utrymme på vald disk och skriv ut resultatet.

    Avslutar med felkod om disken saknas eller om utrymmet underskrider gränsen.
    """

    parser = argparse.ArgumentParser(
        description="Visar ledigt utrymme på en disk och varnar om det börjar ta slut."
    )
    parser.add_argument(
        "disk", nargs="?", default="C", help="Vilken disk som ska kontrolleras"
    )
    args = parser.parse_args()

    disk = args.disk.rstrip(":")

    try:
        anvandning = shutil.disk_usage(f"{disk}:\\")
        totalt_gib = anvandning.total / (1024**3)
        ledigt_gib = anvandning.free / (1024**3)
        andel_ledigt = ledigt_gib / totalt_gib
        print(f"Ledigt diskutrymme: {ledigt_gib:.1f} GiB ({andel_ledigt:.1%})")
    except FileNotFoundError:
        print(f"Disken {disk} finns inte på datorn. Kontrollera bokstaven.")
        sys.exit(1)

    if ledigt_gib < GRANS_GIB:
        print("VARNING: Diskutrymmet underskrider gränsen. Kontrollera och rensa.")
        sys.exit(3)
    else:
        print("OK: Diskutrymmet underskrider inte gränsen.")


if __name__ == "__main__":
    main()
