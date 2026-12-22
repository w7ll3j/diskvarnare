"""Visar ledigt utrymme på vald disk i Windows (C: som standard).

Varnar när utrymmet underskrider gränsen GRANS_GIB.
"""

import argparse
import shutil
import sys

GRANS_GIB: int = 40


def las_disk() -> str:
    """Läs vald diskbokstav från kommandoraden och ta bort eventuellt kolon."""
    parser = argparse.ArgumentParser(
        description="Visar ledigt utrymme på en disk och varnar om det börjar ta slut."
    )
    parser.add_argument(
        "disk", nargs="?", default="C", help="Vilken disk som ska kontrolleras"
    )
    args = parser.parse_args()

    return args.disk.rstrip(":")


def berakna_gib(total: int, free: int) -> tuple[float, float]:
    """Räkna om ledigt utrymme från byte till GiB och andel av hela disken."""
    return free / (1024**3), free / total


def skriv_ledigt_utrymme(gib: float, andel: float) -> bool:
    """Skriv ut ledigt utrymme och returnera False om det underskrider gränsen."""
    print(f"Ledigt diskutrymme: {gib:.1f} GiB ({andel:.1%})")

    if gib < GRANS_GIB:
        print("VARNING: Diskutrymmet underskrider gränsen. Kontrollera och rensa.")
        return False
    print("OK: Diskutrymmet underskrider inte gränsen.")
    return True


def main() -> None:
    """Kontrollera ledigt utrymme på vald disk och skriv ut resultatet.

    Avslutar med felkod om disken saknas eller om utrymmet underskrider gränsen.
    """

    disk = las_disk()

    try:
        anvandning = shutil.disk_usage(f"{disk}:\\")
        ledigt_gib, andel_ledigt = berakna_gib(anvandning.total, anvandning.free)
        utrymme_over_grans = skriv_ledigt_utrymme(ledigt_gib, andel_ledigt)
        if not utrymme_over_grans:
            sys.exit(3)
    except FileNotFoundError:
        print(f"Disken {disk} finns inte på datorn. Kontrollera bokstaven.")
        sys.exit(1)


if __name__ == "__main__":
    main()
