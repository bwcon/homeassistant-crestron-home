"""Every module of the integration must import on the installed Home Assistant.

Run: pip install homeassistant pytest && pytest tests
"""
import importlib
import pathlib
import sys

import pytest

pytest.importorskip("homeassistant")

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

PACKAGE = ROOT / "custom_components" / "crestron_home"
MODULES = sorted(p.stem for p in PACKAGE.glob("*.py") if p.stem != "__init__")


@pytest.mark.parametrize("module", MODULES)
def test_module_imports(module):
    importlib.import_module(f"custom_components.crestron_home.{module}")
