# Hello World

Version 0.2.0 adds a virtual greeting switch. Tap it once for **Hello World**
and again for **Goodbye World**. It starts off on a fresh install and restores
the last position after a restart. No hardware, credentials or external
services are needed.

| Switch | Greeting |
| --- | --- |
| On | Hello World |
| Off | Goodbye World |

[Follow one click from the dashboard to the Python code](docs/learning-guide.md)
and try a small change in a lab.

## Try it locally

1. Copy `custom_components/hello_world` into your Home Assistant configuration
   directory under `custom_components/`. Restart Home Assistant Core.
2. Open **Settings → Devices & services → Add integration** and choose
   **Hello World**.
3. In **Entities**, toggle `switch.hello_world`. Its `greeting`
   attribute and the existing `sensor.hello_world` update together.
   These are the default IDs on a fresh English installation.

## Add the dashboard

Copy [the dashboard](examples/hello-world.yaml) to `/config/hello-world.yaml`.
Add the following to `configuration.yaml`. Merge into existing sections if
needed. The first line enables setup from YAML and can be omitted if you
already added the integration in the UI.

```yaml
hello_world: {}
lovelace:
  dashboards:
    hello-world:
      mode: yaml
      title: Hello World
      icon: mdi:hand-wave-outline
      show_in_sidebar: true
      filename: hello-world.yaml
```

Check the configuration and restart Core. Open **Hello World** in the
sidebar or visit `/hello-world/greeting`. Tap the tile, hand icon or
switch. The greeting appears as text. If you renamed the switch, update the
entity ID in the dashboard file.

To uninstall, remove the YAML entries and dashboard file, remove the
integration in **Devices & services**, delete the component folder and
restart Core.

## Test before release

Run both commands from the project root with the Home Assistant Core 2026.12.3
dependencies installed. Each runs in its own process and temporary configuration.

```sh
# Exercise setup through the UI config flow.
python tests/smoke.py
# Exercise automatic setup from configuration.yaml.
python tests/smoke.py --yaml
```

Both tests check the Marketplace manifest, switch behavior, greeting text,
duplicate prevention, state restoration on reload and removal.

## Marketplace distribution

The repository is structured as one integration. The root `hacs.json` is
Marketplace metadata. All runtime files live in `custom_components/hello_world/`.
Keep personal configuration, backups and credentials outside the repository.

After a public release is available, use **Settings → Marketplace → Add from link**
and enter the public repository URL. Install the integration and finish setup
in **Devices & services**. Test a prerelease on a clean lab before using a
stable release in production. Adding a custom link does not list the project
in the catalog.

[Home Assistant's publishing guide](https://contributors.home-assistant.io/marketplace/guides/integrations/)
