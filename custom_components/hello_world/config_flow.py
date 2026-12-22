"""Set up Hello World from Devices & services."""

from typing import Any

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult

from . import DOMAIN


class HelloWorldConfigFlow(ConfigFlow, domain=DOMAIN):
    """Confirm installation without requiring credentials."""

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Add one greeting switch per Home Assistant installation."""
        if user_input is None:
            return self.async_show_form(step_id="user")
        return self.async_create_entry(title="Hello World", data={})

    async def async_step_import(self, user_input: dict[str, Any]) -> ConfigFlowResult:
        """Set up a lab that has enabled the integration in YAML."""
        return await self.async_step_user(user_input)
