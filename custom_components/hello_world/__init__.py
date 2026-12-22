"""Hello World for Home Assistant."""

import logging

from homeassistant.config_entries import SOURCE_IMPORT, ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.typing import ConfigType
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

DOMAIN = "hello_world"
PLATFORMS = (Platform.SENSOR, Platform.SWITCH)
CONFIG_SCHEMA = cv.empty_config_schema(DOMAIN)
type GreetingEntry = ConfigEntry[DataUpdateCoordinator[bool]]


def greeting(is_on: bool) -> str:
    return "Hello World" if is_on else "Goodbye World"


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Allow a lab to opt in from configuration.yaml or use the UI."""
    if DOMAIN in config and not hass.config_entries.async_entries(DOMAIN):
        hass.async_create_task(
            hass.config_entries.flow.async_init(DOMAIN, context={"source": SOURCE_IMPORT}, data={})
        )
    return True


async def async_setup_entry(hass: HomeAssistant, entry: GreetingEntry) -> None:
    """Share one local on/off value between the switch and sensor."""
    entry.runtime_data = DataUpdateCoordinator[bool](
        hass, logging.getLogger(__name__), name=DOMAIN, config_entry=entry
    )
    entry.runtime_data.async_set_updated_data(False)
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)


async def async_unload_entry(hass: HomeAssistant, entry: GreetingEntry) -> None:
    """Unload all platforms when the entry is removed or reloaded."""
    await hass.config_entries.async_unload_platforms_or_raise(entry, PLATFORMS)
