"""Visar ledigt utrymme på vald disk i Windows (C: som standard).

Varnar när utrymmet underskrider gränsen GRANS_GIB.
"""

import argparse
import ctypes
import os
import shutil
import sys

GRANS_GIB: int = 140


def las_disk() -> str | None:
    """Läs vald diskbokstav från kommandoraden och ta bort eventuellt kolon."""
    parser = argparse.ArgumentParser(
        description="Visar ledigt utrymme på en disk och varnar om det börjar ta slut."
    )
    parser.add_argument(
        "disk", nargs="?", default=None, help="Vilken disk som ska kontrolleras"
    )
    args = parser.parse_args()

    return args.disk


def berakna_gib(total: int, free: int) -> tuple[float, float]:
    """Räkna om ledigt utrymme från byte till GiB och andel av hela disken."""
    return free / (1024**3), free / total


def rapportera_ledigt_utrymme(gib: float, andel: float, disk: str) -> bool:
    """Skriv ut ledigt utrymme och returnera False om det underskrider gränsen."""
    print(f"Ledigt diskutrymme i {disk} {gib:.1f} GiB ({andel:.1%})")

    if gib < GRANS_GIB:
        print("VARNING: Diskutrymmet underskrider gränsen. Kontrollera och rensa.")
        return False
    print("OK: Diskutrymmet underskrider inte gränsen.")
    return True


def visa_ruta(disk: str, ledigt: float) -> None:
    """Visa en varningsruta för disken och vänta tills användaren stänger den."""

    ctypes.windll.user32.MessageBoxW(
        0,
        f"Disk {disk} har {ledigt:.1f} GiB utrymme kvar. Kontrollera och rensa.",
        "VARNING",
        0x30 | 0x40000,
    )


def main() -> None:
    """Kontrollera ledigt utrymme på vald disk och skriv ut resultatet.

    Avslutar med felkod om disken saknas eller om utrymmet underskrider gränsen.
    """
    disk = las_disk()
    if not disk:
        disk_lista = os.listdrives()
    else:
        disk_lista = [disk.rstrip(":\\") + ":\\"]

    diskar_fulla = 0
    for disk in disk_lista:
        try:
            anvandning = shutil.disk_usage(disk)
            disk = disk.rstrip("\\")
            ledigt_gib, andel_ledigt = berakna_gib(anvandning.total, anvandning.free)
            utrymme_over_grans = rapportera_ledigt_utrymme(
                ledigt_gib, andel_ledigt, disk
            )
            if not utrymme_over_grans:
                visa_ruta(disk, ledigt_gib)
                diskar_fulla += 1
        except FileNotFoundError:
            print(f"Disken {disk} finns inte på datorn. Kontrollera bokstaven.")
            sys.exit(1)

    if diskar_fulla:
        sys.exit(3)


if __name__ == "__main__":
    main()
