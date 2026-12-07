"""Platform for scene integration."""
from typing import Any

from homeassistant.components.scene import Scene
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .api import CrestronHomeAPIError
from .const import DOMAIN, LOGGER
from .coordinator import CrestronHomeDataUpdateCoordinator, room_device_info

async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the Crestron Home scenes."""
    coordinator: CrestronHomeDataUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]
    
    entities = []
    
    scenes = coordinator.data.get("scenes", {})
    for scene_id, scene_data in scenes.items():
        entities.append(CrestronHomeScene(coordinator, scene_id))

    # ponytail: quick actions carry no state, so read them once at setup, not on
    # every poll. A new quick action shows after a reload of the integration.
    try:
        quickactions = await coordinator.api.get_quickactions()
    except CrestronHomeAPIError as err:
        LOGGER.debug("Could not fetch quick actions (may not be supported): %s", err)
        quickactions = []
    for quickaction in quickactions:
        if "id" in quickaction:
            entities.append(CrestronHomeQuickAction(coordinator, quickaction))

    async_add_entities(entities)


class CrestronHomeScene(CoordinatorEntity[CrestronHomeDataUpdateCoordinator], Scene):
    """Representation of a Crestron Home scene."""

    def __init__(
        self, coordinator: CrestronHomeDataUpdateCoordinator, scene_id: int
    ) -> None:
        """Initialize the scene."""
        super().__init__(coordinator)
        self._scene_id = scene_id
        
        scene_data = self.coordinator.data["scenes"][self._scene_id]
        room_id = scene_data.get("roomId")
        room_name = self.coordinator.rooms.get(room_id, "")

        self._attr_name = scene_data.get("name")
        self._attr_unique_id = f"{DOMAIN}_scene_{scene_id}"
        
        # One device per Crestron room; the room name becomes the area
        self._attr_has_entity_name = bool(room_name)
        self._attr_device_info = room_device_info(
            coordinator.api.host, room_id, room_name
        )

    async def async_activate(self, **kwargs: Any) -> None:
        """Activate the scene."""
        LOGGER.debug("Recalling scene %s (ID: %s)", self.name, self._scene_id)
        success = await self.coordinator.api.recall_scene(self._scene_id)
        if not success:
            LOGGER.error("Failed to recall scene %s", self.name)
        
        # Scenes are fire-and-forget, but we trigger a coordinator update to fetch modified states
        await self.coordinator.async_request_refresh()


class CrestronHomeQuickAction(Scene):
    """A Crestron Home quick action, shown as a scene."""

    def __init__(
        self, coordinator: CrestronHomeDataUpdateCoordinator, quickaction: dict
    ) -> None:
        """Initialize the quick action."""
        self._api = coordinator.api
        self._quickaction_id = quickaction["id"]

        room_id = quickaction.get("roomId")
        room_name = coordinator.rooms.get(room_id, "")

        self._attr_name = quickaction.get("name")
        self._attr_unique_id = f"{DOMAIN}_quickaction_{self._quickaction_id}"

        # One device per Crestron room; the room name becomes the area
        self._attr_has_entity_name = bool(room_name)
        self._attr_device_info = room_device_info(
            coordinator.api.host, room_id, room_name
        )

    async def async_activate(self, **kwargs: Any) -> None:
        """Run the quick action."""
        LOGGER.debug(
            "Recalling quick action %s (ID: %s)", self.name, self._quickaction_id
        )
        if not await self._api.recall_quickaction(self._quickaction_id):
            LOGGER.error("Failed to recall quick action %s", self.name)
