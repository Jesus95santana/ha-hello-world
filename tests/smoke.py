"""Run with the Home Assistant Core dependencies in an isolated process."""

import argparse
import asyncio
import json
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory

from homeassistant import bootstrap, config_entries, loader
from homeassistant.components.marketplace.repositories.integration import (
    _check_loadable_manifest,
)
from homeassistant.components.marketplace.utils.validate import REPOSITORY_MANIFEST_VALUES
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "hello_world"


async def check(config_dir: str, *, from_yaml: bool) -> None:
    """Use a temporary config directory without an HTTP listener or user account."""
    repo = json.loads((ROOT / "hacs.json").read_text(encoding="utf-8"))
    for key, value in repo.items():
        assert REPOSITORY_MANIFEST_VALUES[key](value) == value
    components = Path(config_dir) / "custom_components"
    copytree(ROOT / "custom_components", components)
    _check_loadable_manifest(components / DOMAIN, DOMAIN)

    hass = HomeAssistant(config_dir)
    loader.async_setup(hass)
    hass.config.skip_pip = True
    try:
        config = {DOMAIN: {}} if from_yaml else {}
        assert await bootstrap.async_from_config_dict(config, hass) is hass
        await hass.async_start()
        entries = hass.config_entries
        context = {"source": config_entries.SOURCE_USER}
        if from_yaml:
            await hass.async_block_till_done()
            (entry,) = entries.async_entries(DOMAIN)
        else:
            form = await entries.flow.async_init(DOMAIN, context=context)
            assert form["type"] == FlowResultType.FORM, form
            result = await entries.flow.async_configure(form["flow_id"], {})
            assert result["type"] == FlowResultType.CREATE_ENTRY, result
            entry = result["result"]
        await hass.async_block_till_done()
        assert entry.state == config_entries.ConfigEntryState.LOADED, entry.state
        assert entry.title == "Hello World"
        entity_id = "sensor.hello_world"
        switch_id = "switch.hello_world"

        def expect(state: str, text: str) -> None:
            switch = hass.states.get(switch_id)
            assert switch is not None, hass.states.async_entity_ids("switch")
            assert switch.name == "Hello World"
            assert switch.state == state, switch
            assert switch.attributes["greeting"] == text
            assert hass.states.get(entity_id).state == text
            print(f"{switch_id} = {state}, {text}")

        async def toggle() -> None:
            await hass.services.async_call(
                "switch", "toggle", {"entity_id": switch_id}, blocking=True
            )
            await hass.async_block_till_done()

        expect("off", "Goodbye World")
        await toggle()
        expect("on", "Hello World")
        await toggle()
        expect("off", "Goodbye World")
        await toggle()
        expect("on", "Hello World")

        duplicate = await entries.flow.async_init(DOMAIN, context=context)
        assert duplicate["type"] == FlowResultType.ABORT
        assert duplicate["reason"] == "single_instance_allowed"
        await entries.async_reload(entry.entry_id)
        await hass.async_block_till_done()
        expect("on", "Hello World")
        await entries.async_remove(entry.entry_id)
        await hass.async_block_till_done()
        assert hass.states.get(entity_id) is None
        assert hass.states.get(switch_id) is None
        print("Passed Marketplace manifest, setup, duplicate, reload and removal checks")
    finally:
        await hass.async_stop(force=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--yaml", action="store_true", help="Test YAML setup instead of the UI")
    args = parser.parse_args()
    with TemporaryDirectory() as config_dir:
        asyncio.run(check(config_dir, from_yaml=args.yaml))
