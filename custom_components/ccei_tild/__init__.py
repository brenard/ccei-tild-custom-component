"""
Custom integration to integrate CCEI Tild pool with Home Assistant.

For more details about this integration, please refer to
https://github.com/brenard/ccei-tild-custom-component
"""

import logging

import voluptuous as vol
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.core_config import Config
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers import entity_registry

from .const import (
    CLIENT,
    CONF_HOST,
    CONF_REFRESH_RATE,
    CONF_REFRESH_RATE_DEFAULT,
    COORDINATOR,
    DOMAIN,
    PLATFORMS,
    SERVICE,
)
from .service import CceiTildService
from .tild import CceiTildClient
from .update_coordinator import CceiTildDataUpdateCoordinator

CONFIG_SCHEMA = vol.Schema(
    {
        DOMAIN: {
            vol.Required(CONF_HOST): str,
            vol.Required(CONF_REFRESH_RATE, default=CONF_REFRESH_RATE_DEFAULT): int,
        }
    },
    extra=vol.ALLOW_EXTRA,
)
LOGGER = logging.getLogger(__name__)


async def async_setup(hass: HomeAssistant, config: Config):
    """Set up this integration using YAML is not supported."""
    return True


async def async_migrate_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Migrate entity unique IDs for renamed keys."""
    if entry.version == 1:
        # Migration 1 -> 2: remove the space in TildFiltrationProgrammingWeekEndModeSwitch
        # _attr_id_key so its unique_id and entity_id match HA 2027.2.0 validation rules.
        old_switch_id_key = "tild_filtration_prog_week_end_mode status"
        new_switch_id_key = "tild_filtration_prog_week_end_mode_status"

        registry = entity_registry.async_get(hass)
        old_unique_id = f"{entry.entry_id}_tild_{old_switch_id_key}"
        new_unique_id = f"{entry.entry_id}_tild_{new_switch_id_key}"

        entity_id = registry.async_get_entity_id("switch", DOMAIN, old_unique_id)
        if entity_id:
            LOGGER.info(
                "Migrating switch unique_id from '%s' to '%s' (%s)",
                old_unique_id,
                new_unique_id,
                entity_id,
            )
            registry.async_update_entity(entity_id, new_unique_id=new_unique_id)
            new_entity_id = f"switch.{new_switch_id_key}"
            if entity_id != new_entity_id and not registry.async_get(new_entity_id):
                registry.async_update_entity(entity_id, new_entity_id=new_entity_id)

        hass.config_entries.async_update_entry(entry, version=2)

    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry):
    """Set up this integration using UI."""
    if hass.data.get(DOMAIN) is None:
        hass.data.setdefault(DOMAIN, {})

    host = entry.data.get(CONF_HOST)
    refresh_rate = entry.data.get(CONF_REFRESH_RATE, CONF_REFRESH_RATE_DEFAULT)

    hass.data[DOMAIN][CLIENT] = CceiTildClient(host, hass=hass)

    coordinator = CceiTildDataUpdateCoordinator(hass, LOGGER, refresh_rate=refresh_rate)
    hass.data[DOMAIN][COORDINATOR] = coordinator

    async def update_listener(hass_arg: HomeAssistant, entry_arg: ConfigEntry):
        """Handle options update."""
        host_val = entry_arg.data.get(CONF_HOST) or entry_arg.options.get(CONF_HOST)
        refresh_rate_val = entry_arg.data.get(
            CONF_REFRESH_RATE,
            entry_arg.options.get(CONF_REFRESH_RATE, CONF_REFRESH_RATE_DEFAULT),
        )
        LOGGER.debug("Options updated: host=%s / refresh rate=%d", host_val, refresh_rate_val)

        hass_arg.data[DOMAIN][CLIENT] = CceiTildClient(host_val, hass=hass_arg)

        LOGGER.debug("Update coordinator refresh interval (%d minutes)", refresh_rate_val)
        hass_arg.data[DOMAIN][COORDINATOR].set_refresh_rate(refresh_rate_val)
        LOGGER.debug("Force update coordinator")
        await hass_arg.data[DOMAIN][COORDINATOR].async_refresh()

    entry.async_on_unload(entry.add_update_listener(update_listener))

    await coordinator.async_refresh()

    hass.data[DOMAIN][SERVICE] = CceiTildService(hass)

    if not coordinator.last_update_success:
        raise ConfigEntryNotReady

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True
