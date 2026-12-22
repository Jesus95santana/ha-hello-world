# Learn Hello World by changing one thing at a time

**Start here.** Open the greeting tile in a test installation. Predict what
will change when you tap it. Tap once, then look at the switch and sensor in
**Developer tools → States**. Can you find the text that the tile displays?

Use the [learning checklist](https://github.com/Jesus95santana/ha-hello-world/issues/32)
to record results. If you need a lab setup, follow the
[local installation steps](../README.md#try-it-locally) first.

## 1. Find the files behind the project

Pick a file and guess what would stop working if it were missing. Check
your guess against the table before making any changes.

| File | What it does |
| --- | --- |
| [README](../README.md) | Explains installation, testing and removal. |
| [hacs.json](../hacs.json) | Tells Marketplace the project name and minimum Home Assistant version. |
| [manifest.json](../custom_components/hello_world/manifest.json) | Identifies the integration, its version and how setup starts. |
| [config_flow.py](../custom_components/hello_world/config_flow.py) | Creates the setup entry from the UI or a YAML import. |
| [\_\_init\_\_.py](../custom_components/hello_world/__init__.py) | Creates one shared on/off value and chooses the greeting text. |
| [switch.py](../custom_components/hello_world/switch.py) | Changes the shared value and restores the previous position. |
| [sensor.py](../custom_components/hello_world/sensor.py) | Reports the greeting as a separate, read-only value. |
| [English labels](../custom_components/hello_world/translations/en.json), [icons](../custom_components/hello_world/icons.json) and [logo](../custom_components/hello_world/brand/icon.png) | Supply names and artwork. |
| [Dashboard example](../examples/hello-world.yaml) | Places a built-in Tile card on a dashboard. |
| [Smoke tests](../tests/smoke.py) | Exercise setup, switching, reload and removal in a temporary configuration. |

**Cleanup exercise.** Which files would you ship with the integration?
Compare your answer with the contents of `custom_components/hello_world/`.
Before simplifying anything, explain which behavior must stay the same.
Run [both setup tests](../README.md#test-before-release) before and after a change.

## 2. Follow one click

An **entity** is something Home Assistant can read or control. This project
creates two. The switch accepts a command. The sensor reports text.

| Action | Switch state | Switch attribute `greeting` | Sensor state |
| --- | --- | --- | --- |
| Turn on | `on` | Hello World | Hello World |
| Turn off | `off` | Goodbye World | Goodbye World |

1. Find `switch.hello_world` and `sensor.hello_world` in **States**. Your IDs
   may differ if you renamed them. Use the tile to change the switch.
2. In [switch.py](../custom_components/hello_world/switch.py), find
   `async_turn_on`. It sends `True` to the shared value holder, called the
   coordinator. Both entities receive that change.
3. Find `greeting()` in [the integration setup](../custom_components/hello_world/__init__.py).
   The switch uses it for an attribute and the sensor uses it for its state.
4. Check the [tile configuration](../examples/hello-world.yaml). The line
   `entity: switch.hello_world` selects the switch. The line
   `state_content: greeting` displays an attribute on that switch.
   The tile can therefore show the greeting even without a sensor card.

**Try a reversible edit.** In the lab's copy of `hello-world.yaml`, change
only the tile's `name` to `My first switch`. Refresh the dashboard from its
three-dot menu. Toggle it twice. The label should change while both greetings
stay the same. Restore the original name and refresh again.

**Check memory.** Turn the switch on and restart Home Assistant Core in the
lab. Expect the switch to come back on and both greetings to read
**Hello World**. Find the code that restores the position in
`async_added_to_hass`. A reload test and a full restart test cover different cases.

## 3. Test the public installation

Use a clean test installation for this exercise. A manually copied component
could hide a download or packaging problem.

1. Compare the repository with the [publishing guide](https://contributors.home-assistant.io/marketplace/guides/integrations/).
   Check the minimum Core version in `hacs.json` and the integration version
   in `manifest.json`. Record the release tag and commit you intend to test.
2. Once the release is published, open **Settings → Marketplace → Add from link**.
   Connect GitHub if prompted and enter
   `https://github.com/Jesus95santana/ha-hello-world`. Install the integration
   and follow any restart prompt.
3. Add **Hello World** under **Settings → Devices & services**. Verify both
   entities before following the [optional dashboard steps](../README.md#add-the-dashboard).
4. When a second release exists, turn the switch on and upgrade through
   Marketplace. Before toggling, check that the switch is still on and
   there is exactly one switch and one sensor. Repeat both rows of the table.
5. Remove the example dashboard and any YAML setup for this integration.
   Remove the integration entry, uninstall through Marketplace and follow
   any restart prompt. Confirm the entities are gone. Reinstall once to
   check that no previous setup is required.

For each test, record the Core version, integration version, action, expected
result and actual result in the issue. If a release is unavailable, leave
that test pending. Keep credentials and personal configuration out of reports.
