"""Konfiguracja globalna aplikacji MedicaApp.

Ten moduł dostarcza jedno źródło prawdy dla ścieżek plików
będących częścią aplikacji desktopowej (baza SQLite, logi).
Specyfikacja projektu wymaga, aby ścieżka do bazy danych była
odseparowana od logiki UI, dlatego inne moduły powinny importować
stałe z tego pliku zamiast tworzyć własne ścieżki.
"""

from __future__ import annotations

from pathlib import Path


# Katalog aplikacji (bieżący katalog repozytorium/instalacji).
APP_DIR = Path(__file__).resolve().parent

# Plik bazy SQLite trzymamy lokalnie w katalogu aplikacji.
DB_FILENAME = "emar.db"
DB_PATH = APP_DIR / DB_FILENAME

# Plik dziennika zdarzeń aplikacji.
LOG_FILENAME = "medicaapp.log"
LOG_PATH = APP_DIR / LOG_FILENAME


def ensure_paths() -> None:
    """Tworzy katalog dla plików aplikacji, jeśli nie istnieje."""

    APP_DIR.mkdir(parents=True, exist_ok=True)


__all__ = ["APP_DIR", "DB_PATH", "LOG_PATH", "ensure_paths"]
