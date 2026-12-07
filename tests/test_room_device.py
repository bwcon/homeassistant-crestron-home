"""Entities group under one device per Crestron room, with the room as area.

Run: pip install homeassistant pytest && pytest tests
"""
import pathlib
import sys

import pytest

pytest.importorskip("homeassistant")

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from custom_components.crestron_home.coordinator import room_device_info  # noqa: E402


def _field(info, key):
    """DeviceInfo is a dict on older Home Assistant and an object on newer."""
    return info[key] if isinstance(info, dict) else getattr(info, key)


def test_room_gets_own_device_with_suggested_area():
    kitchen = room_device_info("host", 7, "Kitchen")
    den = room_device_info("host", 8, "Den")

    assert _field(kitchen, "name") == "Kitchen"
    assert _field(kitchen, "suggested_area") == "Kitchen"
    assert _field(kitchen, "identifiers") != _field(den, "identifiers")


def test_no_room_falls_back_to_processor_device():
    info = room_device_info("host", None, "")

    assert _field(info, "identifiers") == {("crestron_home", "processor_host")}
    assert _field(info, "name") == "Crestron Home Processor"
