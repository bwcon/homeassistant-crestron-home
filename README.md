# Crestron Home Integration for Home Assistant

[![Marketplace and HACS badge](https://img.shields.io/badge/Marketplace%20%2F%20HACS-Default-41BDF5.svg)](https://github.com/hacs/default)
![Home Assistant](https://img.shields.io/badge/Home%20Assistant-Custom%20Component-blue)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Version](https://img.shields.io/badge/version-1.5.1-green)

<!-- ha-marketplace:exclude-start -->
Home Assistant 2026.11 and later:

[![Open your Home Assistant instance and open a repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=bwcon&repository=homeassistant-crestron-home&category=integration)

Home Assistant 2026.10 and earlier, with HACS:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=bwcon&repository=homeassistant-crestron-home&category=integration)
<!-- ha-marketplace:exclude-end -->

An elegant, robust, and local-polling custom integration for Home Assistant that bridges **Crestron Home® OS** (R-Series System Processors) with Home Assistant. It exposes your Crestron Home rooms and devices as native Home Assistant entities with high-performance 2-way polling feedback.

---

## Features

*   **Zero Controller Deployment**: Communicates entirely via Crestron's official local REST Web API (CWS). No custom SIMPL, SIMPL+, or SIMPL# programs need to be loaded onto the processor.
*   **Rooms as Areas**: Each Crestron Home room becomes a Home Assistant area. If the area does not exist, Home Assistant creates it. Each light, shade, scene, and other entity goes in the area of its room.
*   **Room Names on Entities**: Entities show the room name as a prefix, for example "Kitchen All On" and "Kitchen Pots". You can tell entities with the same name apart.
*   **Lights & Dimmers**: Exposes dimmer and switch-type lights with seamless 16-bit to 8-bit brightness scaling (`0-65535` ↔ `0-255`). Optimistic updates ensure near-instant UI reactivity.
*   **Window Shades**: Exposes shades with position scaling (`0-65535` ↔ `0-100% open`).
*   **HVAC / Thermostats**: Full climate control including heating/cooling setpoints, system modes (Off, Heat, Cool, Auto), and fan modes (Auto, On). Handles dual setpoints in Auto mode, and converts Crestron's `DeciFahrenheit` (e.g. `720` for `72.0°F`) and `CelsiusHalfDegrees` (e.g. `235` for `23.5°C`) automatically.
*   **Scenes**: Exposes pre-configured Crestron lighting/shade scenes as native Home Assistant scenes.
*   **Quick Actions**: Exposes Crestron Home quick actions as Home Assistant scenes. Activate the scene to run the quick action.
*   **Door Locks**: Supports locking, unlocking, and real-time status reporting.
*   **Binary Sensors**: Auto-discovers occupancy/motion sensors and door/window contact sensors.
*   **Diagnostic Sensors**: Exposes light level (illuminance in lux) and battery levels.
*   **Keypad Event Bridge**: Monitor physical keypad button presses (Tap, Double Tap, Hold, Release) as HA event entities with a companion automation blueprint.
*   **Configurable Polling**: Adjustable poll interval (10–300 seconds, default 30s) and per-endpoint toggles via the Options Flow — disable unused endpoints to reduce processor load.

---

<!-- ha-marketplace:exclude-start -->
## Installation

### Installation via the Marketplace (Recommended)

For Home Assistant 2026.11 and later. The Marketplace is built into Home Assistant.

1. Click the **Open in Marketplace** badge at the top of this page. As an alternative, open the Marketplace in Home Assistant and search for **Crestron Home**.
2. Install the integration.
3. **Restart** Home Assistant.

### Installation via HACS

For Home Assistant 2026.10 and earlier.

1. Make sure that **HACS** is installed in your Home Assistant instance.
2. Open **HACS** from the Home Assistant sidebar.
3. Search for **Crestron Home** and select it.
4. Click **Download**.
5. **Restart** Home Assistant.

### Manual Installation

1.  Download the repository.
2.  Copy the `custom_components/crestron_home/` folder to your Home Assistant configuration directory under the `custom_components/` directory (create it if it does not exist).
3.  Restart Home Assistant.
<!-- ha-marketplace:exclude-end -->

---

## Configuration

To add the integration, configure it through the Home Assistant frontend:

1.  Navigate to **Settings > Devices & Services**.
2.  Click **Add Integration** in the bottom-right corner.
3.  Search for and select **Crestron Home**.
4.  Fill in the configuration details:
    *   **IP Address or Hostname**: The local IP address of your Crestron system processor.
    *   **Connection Protocol**: Select `https` (recommended) or `http`.
    *   **API Port**: Default is `443` (for HTTPS) or `80` (for HTTP).
    *   **Web API Token**: Enter the authorization token generated from the Crestron Home setup (see instructions below).
    *   **Verify SSL Certificate**: Check this only if you have a valid, trusted SSL certificate loaded on your processor. Leave unchecked (default) to bypass verification for self-signed certificates.
    *   **Keypad Bridge IP** *(optional)*: IP address of the Crestron processor running the Keypad Event Bridge driver. Leave blank to disable keypad event monitoring.
    *   **Keypad Bridge Port** *(optional)*: HTTP port configured in the Keypad Event Bridge driver (default: `9008`).
5.  Click **Submit** to finalize the integration. All entities will be added under a unified "Crestron Home Processor" device.

### How to Retrieve the Web API Token

To connect the integration, you need a token generated by the Crestron Home setup application:

1.  Open the **Crestron Home Setup App** (for installers).
2.  Go to **Settings > Installer Settings > System Control Options > Web API Settings**.
3.  Ensure the Web API is enabled.
4.  Select **Update Token** to generate a new token string.
5.  Copy this token and paste it into the Home Assistant configuration setup.

*Note: If you perform a firmware upgrade on your Crestron processor, you may need to regenerate and update the token.*

---

## Polling Options

> **New in v1.3.0** — Configurable poll interval and per-endpoint toggles to reduce processor load.

After the integration is configured, click **Configure** on the integration card (Settings > Devices & Services > Crestron Home) to access the polling options:

| Option | Default | Description |
|---|---|---|
| **Poll Interval** | 30 seconds | How often to query the processor (10–300 seconds). Lower = faster feedback, higher = less processor load. |
| **Poll Lights** | ✅ Enabled | Query `/cws/api/lights` for dimmer and switch loads |
| **Poll Shades** | ✅ Enabled | Query `/cws/api/shades` for window coverings |
| **Poll Thermostats** | ✅ Enabled | Query `/cws/api/thermostats` for HVAC/climate devices |
| **Poll Sensors** | ✅ Enabled | Query `/cws/api/sensors` for occupancy, contact, and environmental sensors |
| **Poll Scenes** | ✅ Enabled | Query `/cws/api/scenes` for lighting/shade scenes |
| **Poll Door Locks** | ✅ Enabled | Query `/cws/api/doorlocks` for lock devices |

**Tips:**
- Disable endpoints for device types you don't have — e.g., if you have no lights or shades, uncheck those to eliminate 2 API calls per cycle
- The `/cws/api/devices` master endpoint is always polled (required for device discovery)
- Changes take effect immediately — no restart required

---

## Keypad Event Bridge

> **New in v1.2.0** — Monitor physical keypad button presses from your Crestron Home system and trigger Home Assistant automations.

### Requirements

This feature requires the **Crestron Home Keypad Event Bridge** driver installed on your Crestron processor. The driver is a companion Crestron Home Platform Extension that:

1. Creates configurable **Event Channels** (8/16/24/32) as devices in Crestron Home
2. Allows the installer to map keypad button presses to Event Channel actions in **Actions & Events**
3. Serves button press events over a lightweight HTTP REST API

The Keypad Event Bridge driver is an upcoming companion package — stay tuned for its release.

### How It Works

```
Keypad Press → Crestron A&E → Event Channel → HTTP Server → HA Coordinator → HA Event Bus → Automation Blueprint
```

1. In Crestron Home Setup, the installer maps physical keypad buttons to Event Channel actions (RecordTap, RecordDoubleTap, RecordHold, RecordRelease)
2. When pressed, the driver records the event and serves it via HTTP
3. The HA integration polls the bridge endpoint each update cycle
4. New events fire as `crestron_keypad_event` on the HA event bus
5. HA event entities update and automations trigger

### Supported Actions

| Action | Description |
|---|---|
| `Tap` | Single button press |
| `DoubleTap` | Double press |
| `Hold` | Long press / hold |
| `Release` | Button release after hold |

### Automation Blueprint

[![Import Crestron Keypad Controller Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fbwcon%2Fhomeassistant-crestron-home%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fcrestron_home%2Fcrestron_keypad_controller.yaml)

Click the button above to import the blueprint directly into your Home Assistant instance, or manually copy the file from:
```
blueprints/automation/crestron_home/crestron_keypad_controller.yaml
```

**Setup:**
1. Click **Import Blueprint** above (or go to **Settings > Automations & Scenes > Blueprints** and import via URL)
2. Create a new automation from the **Crestron Home Keypad Controller** blueprint
3. Select the **Event Channel Number** (1-32)
4. Configure actions for **Tap**, **Double Tap**, **Hold**, and **Release**

---

## Local Verification & Mock Testing

The repository includes a python-based mock server and test script to verify connection logic offline:

1.  Navigate to the `scratch/` directory (or where you put the mock files).
2.  Run the mock server to simulate a processor:
    ```bash
    python mock_crestron_server.py
    ```
3.  In another terminal, run the test script:
    ```bash
    python test_api_client.py
    ```
This runs a suite of tests ensuring that the async client wrapper authenticates, fetches data, maps levels, and controls devices against the CWS endpoints.

---

## Changelog

### v1.5.1
- Added support for the Home Assistant Marketplace, which is built into Home Assistant 2026.11 and later
- Added the integration category "Smart home hubs" to the manifest, for the Marketplace category filters
- Added an "Open in Marketplace" link to the README and updated the install steps
- No change to how the integration operates

### v1.5.0
- Crestron Home quick actions now show in Home Assistant as scene entities. Activate the scene to run the quick action
- Each quick action goes in the area of its Crestron Home room, with the room name as a prefix
- The integration reads the quick action list one time at startup. To see a new quick action, reload the integration

### v1.4.0
- Crestron Home rooms now map to Home Assistant areas. Each room becomes one device, and Home Assistant puts that device in the area with the same name. If the area does not exist, Home Assistant creates it
- Entities in a room now show the room name as a prefix, for example "Kitchen All On" and "Kitchen Pots". Entities with no room keep their plain name
- Existing installs update in place. Entity IDs, history, and automations do not change
- Fixed the setup dialog message for a wrong Web API token. It now shows "Authentication failed", not "An unexpected error occurred"

### v1.3.2
- Fixed setup failure on Home Assistant 2026.12: `ImportError: cannot import name 'UnitOfTemperature' from 'homeassistant.components.climate'`. The climate platform now imports `UnitOfTemperature` from `homeassistant.const`
- Added a test that imports every module of the integration against the installed Home Assistant

### v1.3.1
- Fixed brand images: icon/logo are now true PNGs at 256 px with @2x variants (previous icons were JPEGs renamed to .png, which Home Assistant rejected and showed a placeholder for)

### v1.3.0
- Configurable poll interval (10–300 seconds) via Options Flow — default relaxed to 30s
- Per-endpoint polling toggles: enable/disable lights, shades, thermostats, sensors, scenes, and locks individually
- Options take effect immediately without restart
- Fixed keypad bridge `async_get_clientsession` import path
- Addressed community feedback on processor load from 7-endpoint parallel polling (thanks @CRJav)

### v1.2.0
- Added Keypad Event Bridge support (event platform, coordinator polling, automation blueprint)
- New optional config fields for keypad bridge IP/port
- Version bump

### v1.1.0
- Complete thermostat rewrite (correct CWS field names, PascalCase modes, list-based setpoints)
- Fixed dimmer detection (case-insensitive subType, level field inference)
- Coordinator rewrite to poll all 7 CWS endpoints in parallel
- Graceful degradation for optional endpoints

### v1.0.0
- Initial release with lights, shades, thermostats, scenes, locks, sensors, binary sensors
