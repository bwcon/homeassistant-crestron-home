"""Quick actions are read from /quickactions and shown as scene entities.

Run: pip install homeassistant pytest && pytest tests
"""
import asyncio
import types

from test_api_auth import _Response, _api  # also sets sys.path and skips without HA

from custom_components.crestron_home.scene import CrestronHomeQuickAction  # noqa: E402

# Shape as returned by a CP4-R, Crestron Home OS 4.
PAYLOAD = {
    "quickActions": [{"id": 53088, "name": "Fan Auto Off - 30min", "roomId": 7}],
    "version": "2.000",
}


def test_get_quickactions_reads_quickactions_key():
    api = _api(_Response(200, {"AuthKey": "k"}), _Response(200, PAYLOAD))
    assert asyncio.run(api.get_quickactions()) == PAYLOAD["quickActions"]


def test_quickaction_entity_recalls_its_id():
    recalled = []

    async def recall_quickaction(quickaction_id):
        recalled.append(quickaction_id)
        return True

    coordinator = types.SimpleNamespace(
        api=types.SimpleNamespace(host="host", recall_quickaction=recall_quickaction),
        rooms={7: "Kitchen"},
    )
    entity = CrestronHomeQuickAction(coordinator, PAYLOAD["quickActions"][0])

    assert entity.unique_id == "crestron_home_quickaction_53088"
    assert entity.name == "Fan Auto Off - 30min"
    assert entity.has_entity_name is True

    asyncio.run(entity.async_activate())
    assert recalled == [53088]
