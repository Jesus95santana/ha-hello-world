"""A virtual switch for the greeting tile."""

from typing import Any

from homeassistant.components.switch import SwitchEntity
from homeassistant.const import STATE_ON
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.restore_state import RestoreEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from . import GreetingEntry, greeting


async def async_setup_entry(
    hass: HomeAssistant,
    entry: GreetingEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Register the greeting switch."""
    async_add_entities([GreetingSwitch(entry.runtime_data)])


class GreetingSwitch(CoordinatorEntity, SwitchEntity, RestoreEntity):
    """Toggle a local greeting without controlling any hardware."""

    _attr_has_entity_name = True
    _attr_translation_key = "greeting"
    _attr_unique_id = "hello_world_switch"

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        previous = await self.async_get_last_state()
        if previous is not None:
            self.coordinator.async_set_updated_data(previous.state == STATE_ON)

    @property
    def is_on(self) -> bool:
        return self.coordinator.data

    @property
    def extra_state_attributes(self) -> dict[str, str]:
        return {"greeting": greeting(self.is_on)}

    async def async_turn_on(self, **kwargs: Any) -> None:
        self.coordinator.async_set_updated_data(True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        self.coordinator.async_set_updated_data(False)
