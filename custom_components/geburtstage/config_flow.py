"""Config flow for Geburtstage."""

from __future__ import annotations

from typing import Any

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult

from .const import DOMAIN, integration_name


class GeburtstageConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle the (single) config flow."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Confirm the setup. All further configuration happens in the sidebar panel."""
        if user_input is not None:
            return self.async_create_entry(title=integration_name(self.hass.config.language), data={})
        return self.async_show_form(step_id="user")
