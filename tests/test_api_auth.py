"""Login errors must keep their type so the config flow shows the right message.

Run: pip install homeassistant pytest && pytest tests
"""
import asyncio
import pathlib
import sys

import pytest

pytest.importorskip("homeassistant")

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from custom_components.crestron_home.api import (  # noqa: E402
    CrestronHomeAPI,
    CrestronHomeAuthError,
)


class _Response:
    def __init__(self, status, payload):
        self.status = status
        self._payload = payload

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    def raise_for_status(self):
        pass

    async def json(self):
        return self._payload


class _Session:
    """Stand-in for aiohttp.ClientSession. Returns the queued responses in order."""

    def __init__(self, *responses):
        self._responses = list(responses)

    def get(self, *args, **kwargs):
        return self._responses.pop(0)


def _api(*responses):
    return CrestronHomeAPI("host", 443, "https", "token", session=_Session(*responses))


def test_login_401_raises_auth_error():
    with pytest.raises(CrestronHomeAuthError):
        asyncio.run(_api(_Response(401, {})).authenticate())


def test_login_without_authkey_raises_auth_error():
    with pytest.raises(CrestronHomeAuthError):
        asyncio.run(_api(_Response(200, {})).authenticate())


def test_request_keeps_auth_error_from_relogin():
    # Login works, the request gets 401, then the second login gets 401.
    api = _api(_Response(200, {"AuthKey": "k"}), _Response(401, {}), _Response(401, {}))
    with pytest.raises(CrestronHomeAuthError):
        asyncio.run(api.request("GET", "/rooms"))
