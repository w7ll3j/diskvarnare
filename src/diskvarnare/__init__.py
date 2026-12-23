"""Visar ledigt utrymme på en vald disk eller alla hittade diskar i Windows.

Varnar när utrymmet underskrider gränsen GRANS_ANDEL.
"""

import argparse
import ctypes
import os
import shutil
import sys

GRANS_ANDEL: float = 0.05


def las_disk() -> str | None:
    """Läs eventuell diskbokstav från kommandoraden, None om ingen angavs."""
    parser = argparse.ArgumentParser(
        description="Visar ledigt utrymme på diskar och varnar om det börjar ta slut."
    )
    parser.add_argument(
        "disk",
        nargs="?",
        default=None,
        help="diskbokstav att kontrollera, t.ex. D (utelämna för alla diskar)",
    )
    args = parser.parse_args()

    return args.disk


def berakna_gib(total: int, free: int) -> tuple[float, float]:
    """Räkna om ledigt utrymme från byte till GiB och ledig andel av disken."""
    return free / (1024**3), free / total


def rapportera_ledigt_utrymme(gib: float, andel: float, disk: str) -> bool:
    """Skriv ut ledigt utrymme och returnera False om det underskrider gränsen."""
    print(f"Ledigt diskutrymme i {disk} {gib:.1f} GiB ({andel:.1%})")

    if andel < GRANS_ANDEL:
        print(
            f"VARNING: Diskutrymmet underskrider gränsen ({GRANS_ANDEL:.1%}). Kontrollera och rensa."
        )
        return False
    print(f"OK: Diskutrymmet underskrider inte gränsen ({GRANS_ANDEL:.1%}).")
    return True


def visa_ruta(disk: str, ledigt: float, andel: float) -> None:
    """Visa en varningsruta för disken och vänta tills användaren stänger den."""

    ctypes.windll.user32.MessageBoxW(
        0,
        f"Disk {disk} har {ledigt:.1f} GiB ({andel:.1%}) utrymme kvar. Kontrollera och rensa.",
        "VARNING",
        0x30 | 0x40000,
    )


def main() -> None:
    """Kontrollera en vald disk eller alla hittade diskar.

    Avslutar med felkod om en vald disk saknas, om någon disk underskrider
    gränsen eller om någon disk inte kan läsas.
    """
    disk = las_disk()
    if not disk:
        disk_lista = os.listdrives()
    else:
        disk_lista = [disk.rstrip(":\\") + ":\\"]

    diskar_fulla = 0
    diskar_inte_lasbara = 0
    for disk in disk_lista:
        try:
            anvandning = shutil.disk_usage(disk)
            disk = disk.rstrip("\\")
            ledigt_gib, andel_ledigt = berakna_gib(anvandning.total, anvandning.free)
            utrymme_over_grans = rapportera_ledigt_utrymme(
                ledigt_gib, andel_ledigt, disk
            )
            if not utrymme_over_grans:
                visa_ruta(disk, ledigt_gib, andel_ledigt)
                diskar_fulla += 1
        except FileNotFoundError:
            print(f"Disken {disk} finns inte på datorn. Kontrollera bokstaven.")
            sys.exit(1)
        except OSError as fel:
            print(f"Kunde inte läsa disken: {disk}\n{fel}")
            diskar_inte_lasbara += 1

    if diskar_fulla:
        sys.exit(3)
    if diskar_inte_lasbara:
        sys.exit(4)


if __name__ == "__main__":
    main()
