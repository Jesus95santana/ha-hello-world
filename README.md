# Hello World

Version 0.2.0 adds a virtual greeting switch. Tap it once for **Hello World**
and again for **Goodbye World**. It starts off on a fresh install and restores
the last position after a restart. No hardware, credentials or external
services are needed.

| Switch | Greeting |
| --- | --- |
| On | Hello World |
| Off | Goodbye World |

## Start with Docker Compose

**Already using the `ha_config` volume?** [Copy your existing data](#move-an-existing-docker-lab)
before starting the updated Compose file. An empty `config/` starts a new lab.

Install Docker with Compose v2 or newer. From a fresh clone, run these commands
in the repository root. Each developer gets a separate Home Assistant 2026.12.3
instance with its own account and data.

```sh
# Create a private folder for Home Assistant and copy the local defaults.
mkdir -m 700 config
cp .env.example .env

# Optional on Linux with standard Docker. Make new files editable by your user.
# Skip this line with rootless Docker or Docker Desktop.
echo "HA_USER=$(id -u):$(id -g)" >> .env

# Validate the settings, then download and start Home Assistant.
docker compose config --quiet
docker compose up -d
```

Open [Home Assistant](http://127.0.0.1:8123) once startup finishes. If the port
is busy, set `HA_PORT=8124` in `.env`, run `docker compose up -d` again and use
port 8124 in the URL. The default time zone is `America/New_York`.

1. Create a local test account in the browser. Keep passwords out of `.env`.
2. Go to **Settings → Devices & services → Add integration**, select
   **Hello World** and confirm. Compose already mounts the integration.
3. Under **Entities**, toggle `switch.hello_world` and check that
   `sensor.hello_world` matches the table above.
4. In `custom_components/hello_world/__init__.py`, change the on greeting in
   `greeting()`. Restart the service below and check the sensor again. Undo
   the edit and restart once more to restore the original text.

```sh
# Reload Python changes from your checkout.
docker compose restart homeassistant

# Inspect startup errors. If an edit broke setup, undo it and restart again.
docker compose logs --tail 100 homeassistant

# Stop the lab and keep your account, settings and switch state for next time.
docker compose down
```

Run `docker compose up -d` to resume. Each checkout has its own local data.

| In your checkout | Inside Home Assistant | Purpose |
| --- | --- | --- |
| `config/` | `/config` | Private settings, accounts, history and logs. Git ignores this folder. |
| `custom_components/hello_world/` | `/config/custom_components/hello_world` | Tracked Python source, mounted read-only. |

Open `config/configuration.yaml` or `config/home-assistant.log` to investigate
the lab. Keep secrets, logs and `.storage/` private. Back up `config/` before
deleting or cleaning your checkout. Even `docker compose down --volumes`
leaves this bind mount on disk, but `git clean -fdx` can delete it.

To start fresh, stop the lab with `docker compose down`, move `config/` to a
private backup outside the checkout and create a new folder with
`mkdir -m 700 config`. Use a separate instance without the mounted integration
for Marketplace installation tests.

### Move an existing Docker lab

After pulling the update, let Home Assistant finish starting if it is running.
Run these commands once on each computer that used the previous Compose file.
Keep your existing `.env`.

```sh
# Stop Home Assistant and copy the old volume, including hidden files.
./scripts/migrate-config.sh

# Optional on Linux with standard Docker. Skip with rootless Docker or Docker Desktop.
echo "HA_USER=$(id -u):$(id -g)" >> .env

# Start with the copied data.
docker compose up -d
```

The script reads `ha-hello-world_ha_config` and refuses to overwrite `config/`.
If you used a different project name, find the volume with `docker volume ls`
and pass its name to the script as the first argument. If you already started
a fresh lab, stop it and move its `config/` to a private backup first.
Check your account and switch state before retiring the original volume.

## Install manually in an existing test instance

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
Keep personal configuration, backups and credentials out of Git.

After a public release is available, use **Settings → Marketplace → Add from link**
and enter the public repository URL. Install the integration and finish setup
in **Devices & services**. Test a prerelease on a clean lab before using a
stable release in production. Adding a custom link does not list the project
in the catalog.

[Home Assistant's publishing guide](https://contributors.home-assistant.io/marketplace/guides/integrations/)
