"""A local greeting to verify that the integration loaded."""

from homeassistant.components.sensor import SensorEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from . import GreetingEntry, greeting


async def async_setup_entry(
    hass: HomeAssistant,
    entry: GreetingEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Register the greeting sensor."""
    async_add_entities([GreetingSensor(entry.runtime_data)])


class GreetingSensor(CoordinatorEntity, SensorEntity):
    """Display a greeting without polling or network requests."""

    _attr_has_entity_name = True
    _attr_translation_key = "greeting"
    _attr_unique_id = "hello_world"

    @property
    def native_value(self) -> str:
        return greeting(self.coordinator.data)
