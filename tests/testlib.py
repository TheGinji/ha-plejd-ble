"""De testbibliotheek van Home Assistant, welke versie er ook is geïnstalleerd.

Vanaf Home Assistant 2026.11 hoort bij elke versie een officieel pakket:
pytest-homeassistant. Voor Home Assistant 2026.10 bestaat alleen de oude
bibliotheek pytest-homeassistant-custom-component. De tests halen alles wat
daaruit komt via dit bestand op, zodat ze op allebei draaien.
"""

from __future__ import annotations

try:
    from pytest_homeassistant.common import (
        MockConfigEntry,
        async_fire_time_changed,
        mock_restore_cache_with_extra_data,
    )

    OLD_LIBRARY = False
except ImportError:  # Home Assistant 2026.10: de oude testbibliotheek
    from pytest_homeassistant_custom_component.common import (  # type: ignore[no-redef]
        MockConfigEntry,
        async_fire_time_changed,
        mock_restore_cache_with_extra_data,
    )

    OLD_LIBRARY = True

__all__ = [
    "OLD_LIBRARY",
    "MockConfigEntry",
    "async_fire_time_changed",
    "mock_restore_cache_with_extra_data",
]
