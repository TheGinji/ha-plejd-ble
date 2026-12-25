# Plejd BLE (revised)

[![HACS: Custom repository](https://img.shields.io/badge/HACS-Custom%20repository-orange.svg)](https://hacs.xyz/docs/faq/custom_repositories/)
[![Home Assistant: tested on 2026.10, 2026.11 and 2026.12](https://img.shields.io/badge/Home%20Assistant-tested%20on%202026.10%2C%202026.11%20and%202026.12-41BDF5.svg)](https://www.home-assistant.io/)
[![Release](https://img.shields.io/github/v/release/TheGinji/ha-plejd-ble?include_prereleases)](https://github.com/TheGinji/ha-plejd-ble/releases)
[![Tests](https://github.com/TheGinji/ha-plejd-ble/actions/workflows/tests.yaml/badge.svg)](https://github.com/TheGinji/ha-plejd-ble/actions/workflows/tests.yaml)
[![Validate](https://github.com/TheGinji/ha-plejd-ble/actions/workflows/validate.yaml/badge.svg)](https://github.com/TheGinji/ha-plejd-ble/actions/workflows/validate.yaml)
[![License: MIT](https://img.shields.io/github/license/TheGinji/ha-plejd-ble)](LICENSE)
[![Stars](https://img.shields.io/github/stars/TheGinji/ha-plejd-ble?style=social)](https://github.com/TheGinji/ha-plejd-ble/stargazers)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-support%20the%20maker-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/theginji)

![Plejd BLE (revised): Plejd lighting over Bluetooth for Home Assistant](https://raw.githubusercontent.com/TheGinji/ha-plejd-ble/main/docs/images/hero.svg)

Home Assistant integration for Plejd lighting over Bluetooth (BLE), built on [pyplejd](https://github.com/thomasloven/pyplejd). You get your lights, relays, buttons and motion sensors in Home Assistant, without a pile of extra entities.

In Home Assistant and HACS this integration is called **Plejd BLE (revised)**. The addition is there to tell it apart from [hass-plejd](https://github.com/thomasloven/hass-plejd), which calls itself "Plejd BLE". It is a different integration, not a newer version of the one by Thomas Lovén.

> **Unofficial.** This project is not made, approved or supported by Plejd. Plejd is a trademark of Plejd AB.
>
> **Test version.** It has been tested with automated tests and on one real installation, but not yet on many different ones. See [Quality](#quality).

## Is this for you?

A well-known Plejd integration already exists: [hass-plejd](https://github.com/thomasloven/hass-plejd). It is older and broader: according to its README it supports more devices, such as thermostats. Choose it if you need that.

Plejd BLE is for you if you mostly have lights, dimmers, relays, buttons and motion sensors and want a tidy list of entities.

It is also built to cope with things going wrong, and to show you what happened. We read the current code of hass-plejd and pyplejd on 25 November 2026 to see where Plejd BLE differs:

- **A connection that hangs is replaced.** pyplejd does not notice when a connection stops answering. A keep-alive without an answer is tried again on the same connection, and the connection is only replaced when Bluetooth reports it as closed. With hass-plejd the entities then stay available while nothing arrives. Plejd BLE checks the connection about every three minutes. A connection that is open but no longer answers is dropped and made again, with a warning in the log.
- **Diagnostics about behaviour.** The file from **Download diagnostics** shows the connection events, failed keep-alives, how many commands a device confirmed and how long that took, unprocessable messages, the age of the stored device list and, per device, signal and last seen. It contains no names, addresses, passwords or keys. The diagnostics file of hass-plejd holds the (redacted) site configuration from the Plejd cloud instead.
- **A notice when it matters.** After five minutes without a connection Home Assistant shows a notice under Repairs, which disappears by itself when the connection is back. A short interruption gives no notice. We found no such notices in hass-plejd.
- **A stored device list with a limit.** Both integrations keep a copy of the device list. hass-plejd asks the cloud at every start and uses its copy only when that fails. It saves the copy when Home Assistant stops and does not tell you how old it is. Plejd BLE starts from the stored list when it is at most seven days old, so a start does not depend on the cloud, and it shows a notice when the list could not be refreshed for more than seven days.
- **The tile reacts at once.** With hass-plejd a light changes in Home Assistant only when the device reports back, about a second later. Plejd BLE shows the new state right away, and falls back to the last reported state if the device does not confirm within five seconds.
- **One bad message does not stop it.** A message from the mesh that pyplejd cannot handle is caught. Only that message is lost.

Both integrations reconnect by themselves when the connection drops. Plejd BLE tries again after 10, 30, 60 and 120 seconds, and after that every few minutes. If the device you are connected through drops out, another one takes over. That took about a second in one of our tests and about a minute in the other (see Limitations).

All of this on our side is covered by automated tests. What we also saw on a real installation is under [Tested on a real installation](#tested-on-a-real-installation).

An example of the tidy list, measured by the maker on one installation with 31 devices, without a Bluetooth connection (so this is about counts, not about behaviour): hass-plejd had 225 active entities there. That is 18 lights, 62 button events, 17 switches for choosing the Bluetooth input, 62 binary sensors, 60 sensors, 2 scenes and 4 scene events. The binary sensors and sensors are mostly diagnostics, such as connection, signal strength and "last seen". Plejd BLE (version 0.2.2, without scenes yet) had 86 active entities on the same installation: the 18 lights, the 62 button events, 2 motion sensors and a few diagnostic entities (a refresh button, a connection sensor and the battery level of the motion sensors). Last seen and signal strength per device exist too, but are off until you need them. With all diagnostics on, that makes 121. Since version 0.2.3 the visible Plejd scenes are added on top. With them, Home Assistant lists 125 entities for the same installation (version 0.2.17). The choice of Bluetooth input lives in the options instead of separate switches.

They **cannot run at the same time**, because a Plejd device holds only one Bluetooth connection at a time.

## What it looks like

These cards are made with the entities of Plejd BLE. The maker's Home Assistant is in Dutch, so the images are redrawn from screenshots of the maker's own dashboard, with English labels and the real values.

![Connection with the Plejd mesh and the cloud](https://raw.githubusercontent.com/TheGinji/ha-plejd-ble/main/docs/images/connection.svg)

![Lights, motion sensors and batteries](https://raw.githubusercontent.com/TheGinji/ha-plejd-ble/main/docs/images/devices.svg)

## Installation

Plejd BLE is not in the default HACS list yet. Add it as a custom repository:

1. Open HACS, tap the three dots and choose **Custom repositories**.
2. Paste `https://github.com/TheGinji/ha-plejd-ble`, choose the category **Integration** and add it.
3. Search for **Plejd BLE (revised)** in HACS and download it.
4. Restart Home Assistant.

You need:
- A Bluetooth adapter in Home Assistant, or an [ESPHome Bluetooth proxy](https://esphome.io/components/bluetooth_proxy.html) within range of your Plejd devices.
- An account for the Plejd app.

Requires Home Assistant 2026.10 or newer. HACS checks this when you install. Tested with 2026.10, 2026.11 and 2026.12, see [Quality](#quality) for what was tested where.

Languages: Dutch and English. German and French texts are included too, but they were translated with AI and have not been reviewed by a native speaker. Feedback is welcome from anyone who reads and writes these languages.

## Setup

1. Go to **Settings → Devices & services → Add integration** and choose **Plejd BLE (revised)**. The list shows two integrations called Plejd BLE. Ours has a lamp as its icon.
2. Log in with your Plejd app account. If you have several sites, pick one.
3. Done. Your devices appear with the name and room from the Plejd app.

**Options.** Via the three dots next to the integration, under **Configure**, you choose which devices on mains power may serve as the Bluetooth entry point. Remove a device if the Bluetooth signal there is weak or unstable. At least one must remain.

Next to each device you see the signal strength that Home Assistant currently receives from that device, averaged over the last ten measurements, roughly the last ten minutes. 🟢 is good (-65 dBm or better), 🟠 is fair (down to -80 dBm), 🔴 is poor (weaker than -80 dBm) and ⚪ means there is no recent measurement. The device you are connected through right now has 🔗 in front. It sends no signal data while the connection is open, so it shows its measurement from the start of the connection for the first fifteen minutes, and after that only a dash. These are Bluetooth rules of thumb, not Plejd values. They describe what your Bluetooth adapter or proxy hears, not what the devices hear from each other.

![The options dialog just after connecting and after fifteen minutes](https://raw.githubusercontent.com/TheGinji/ha-plejd-ble/main/docs/images/options.svg)

The same dialog on the maker's installation, redrawn with English names: just after connecting, and fifteen minutes later without a new connection.

Your password is stored in Home Assistant. The Plejd cloud is only used to fetch your device list and the Bluetooth keys. When Home Assistant restarts, the integration uses the stored list, as long as it is at most seven days old. If you reload the integration yourself, or tap **Refresh device list**, the list is fetched fresh. Control itself always goes over Bluetooth.

## Supported devices

Plejd BLE goes by what the Plejd cloud says a device is (its output type and abilities), not by its model number. A model that is not in the table can therefore still work, if Plejd reports it as a light, a relay, a button or a motion sensor.

These are the models on the maker's own installation, where the tests on real hardware were done:

| Model | What it is | In Home Assistant |
| --- | --- | --- |
| DIM-02-LC2 | 2-channel dimmer LED | `light` |
| DWN-02, DWN-02-LC | Downlight | `light` |
| LED-75-H | LED driver 75 W | `light` |
| CCL-01, OUT-02 | Product name not known to us, so the model number is the name | `light` |
| REL-01-2P | Relay 16 A, set as a lamp in the Plejd app | `light` |
| WPH-01-LC | Wireless push button | `event` per button |
| WMS-01 | Wireless motion sensor | `binary_sensor` and a battery `sensor` |

The product name comes from the first two parts of the model number, so WPH-01-LC is a WPH-01.

Not tested, but expected to work: other dimmers, LED drivers and downlights that Plejd reports as lights (such as DIM-01 and OUT-01), and relays and smart plugs (such as REL-01, REL-02 and SPR-01) that Plejd reports as a relay. Those show up as `switch`. A relay only shows up as a `switch` if its output is set to something other than a light point in the Plejd app. See [Tested on a real installation](#tested-on-a-real-installation).

Not supported: thermostats (TRM-01), blind controllers (JAL-01) and the rotary dial.

## What you get

| What | In Home Assistant |
| --- | --- |
| Light or dimmer | `light`, with brightness and, if the light supports it, color temperature. The last known color temperature is kept after a restart |
| Relay | `switch` |
| Scene | `scene`, activates a scene from the Plejd app. Hidden scenes are skipped |
| Button on a panel | `event` per button, with `press` and `release` |
| Motion sensor | `binary_sensor`, with the light level as an extra attribute |
| Refresh device list | `button`, fetches the list from the Plejd cloud again |
| Bluetooth mesh connection | `binary_sensor`, diagnostic. Also shows which device you are connected through (`connected_via`) |
| Connected via | `sensor`, diagnostic. The name of the device you are currently connected to the mesh through, or unknown without a connection |
| Battery level | `sensor` on motion sensors, diagnostic. The raw value from the device, not a percentage. The last value is kept, also after a restart and without a connection |
| Last cloud sync | `sensor`, diagnostic and off by default |
| Last seen and signal strength | `sensor`, two per device on mains power, diagnostic and off by default |

Names come from the Plejd app. If a device has no name there, it gets Plejd's product name, for example "Wireless push button". For a model whose product name we do not know, the model number is used. The same name in the same room is numbered. Home Assistant itself puts the room in front of the entity ID, for example `light.bedroom_1_ceiling_light`.

Devices that Plejd marks as hidden for integrations are skipped.

Activating a scene is one message to the mesh, instead of one message per light. If you want several lights to switch as simultaneously as possible, create a scene in the Plejd app and use that. What the scene does is set up there. If a scene is activated by a switch, the Plejd app or a schedule, Plejd BLE records that in the scene's `last_triggered` attribute. An automation can react to that with a state trigger on that attribute:

```yaml
triggers:
  - trigger: state
    entity_id: scene.evening_switches
    attribute: last_triggered
```

This also happens when Home Assistant itself activates the scene. So do not let an automation activate the same scene it triggers on, or it will loop. A change of only an attribute does not show up in the logbook or history of the scene.

When you control a light or a relay, Home Assistant shows the new state right away. A Plejd device reports its own state back only after about a second. As soon as the device reports the new state, only what the device reports counts again. If no report arrives within five seconds, the tile falls back to the last reported state. Color temperature is never assumed: you see it only once the device reports it.

On/off and brightness are requested by Plejd BLE at every connection, for relays too. That needs pyplejd 0.22.3: the package of pyplejd 0.22.1 dropped the relay's answer, so a relay showed as unknown after a restart until its next state change. Plejd only reports color temperature when it changes. That is why Plejd BLE keeps the last known value, even when the light is off, and shows it until the light reports its own value. From pyplejd 0.22.3 on, pyplejd also asks a light with color temperature for its value when it has none yet. So a change made in the Plejd app while Home Assistant was not connected is picked up at the next connection. This has been seen on a real light, see [Tested on a real installation](#tested-on-a-real-installation). A light that is set to dim to warm in the Plejd app cannot be set to a color temperature. On the maker's installation such lights show brightness only in Home Assistant.

Plejd BLE measures signal strength and last-seen time itself, once a minute, for every device on mains power. Home Assistant does not pass on a message that is identical to the previous one, and Plejd devices keep sending the same one, so Plejd BLE asks for the next message every minute. Last seen is therefore accurate to the minute. This is deliberately not the value from pyplejd: that one keeps the strongest value ever seen and so says nothing about now. Battery-powered devices rarely report, so this is not meant for them. The device you are connected through is different: in our measurements its last seen and signal strength stay at the values from the start of the connection, probably because a device does not advertise while it holds a connection (our assumption). For that device, last seen is therefore the time of the last successful keep-alive, which runs about every three minutes, and the signal strength is unknown once its measurement is older than fifteen minutes. The battery level is shown raw, because pyplejd itself is not sure whether the scale is 0 to 255. A sensor rarely reports its battery, so the last value stays until a new one arrives. After the hardware test we will check whether a percentage can be made of it.

## Use cases

- **Use Plejd panels for more than lights.** Every button on a Plejd panel is an `event` entity. A press can start anything in Home Assistant: lights of another brand, a media player or a script.
- **One command for a whole room.** Activate a Plejd scene from a dashboard, a voice assistant or an automation. It is one message to the mesh, so the lights follow each other closely.
- **Let other systems use the motion sensors.** A Plejd motion sensor is a `binary_sensor`. It can also switch heating or ventilation, or send you a message, not only Plejd lights.
- **Follow what Plejd does by itself.** A scene that a wall switch, the Plejd app or a schedule activates updates the `last_triggered` attribute of the scene. An automation can react to that.
- **Keep an eye on the mesh.** Get a message when the Bluetooth connection is lost, or turn on the last-seen sensors to notice a device that stopped answering, for example because it was switched off at the fuse box.

## Examples

The entity IDs are examples. Use the ones from your own installation. Another example, for scenes, is under [What you get](#what-you-get).

**A Plejd button controls something else.** A press on button 1 of a panel toggles a light of another brand:

```yaml
triggers:
  - trigger: state
    entity_id: event.hallway_panel_button_1
conditions:
  - condition: template
    value_template: "{{ trigger.to_state.attributes.event_type == 'press' }}"
actions:
  - action: light.toggle
    target:
      entity_id: light.living_room_lamp
```

**A message when the connection is gone.** Home Assistant shows a notice under Repairs after five minutes without a connection. If you also want a message on your phone, use the connection sensor of the Plejd BLE device and replace `notify.notify` with your own notify action:

```yaml
triggers:
  - trigger: state
    entity_id: binary_sensor.plejd_ble_bluetooth_mesh_connection
    to: "off"
    for: "00:05:00"
actions:
  - action: notify.notify
    data:
      title: Plejd
      message: No Bluetooth connection to the Plejd mesh for five minutes.
```

## Troubleshooting

**Everything is "unavailable".** There is no Bluetooth connection to your Plejd mesh. Check that the adapter or proxy is within range of a Plejd device that runs on mains power. If you have only one such device, then according to the hass-plejd README Home Assistant cannot connect at the same time as the Plejd app or a GWY-01.

**A new or renamed light or scene is missing.** You added or changed a light or scene in the Plejd app, but Home Assistant used the stored list. Tap **Refresh device list**, or reload the integration via the three dots next to it. A restart of Home Assistant is not enough for this. A scene that is marked as hidden in the Plejd app does not appear in Home Assistant.

**Notice "Plejd cloud is not reachable".** The device list could not be refreshed for more than seven days. The integration keeps working with the stored list, but new or renamed devices only appear once the cloud is reachable again. You can try again with the **Refresh device list** button.

**Notice "No Bluetooth connection to the Plejd mesh".** This appears under Repairs when there has been no connection for five minutes. It disappears by itself as soon as the connection is back. A short interruption does not give a notice, such as the recovery after the device you are connected through drops out, which took between a second and about a minute in our tests. If you get the notice, check that the Bluetooth adapter or proxy works and is within range of a Plejd device that runs on mains power.

**Warning "A message from the Plejd mesh could not be processed".** This comes from pyplejd, which could not handle a message with empty content before version 0.22.3 and may still fail on other messages it does not know. Plejd BLE catches it, and only that one message is lost. You see the warning at most once per start. The number and kind of error are in the diagnostics.

**Which device am I connected through?** Look at the **Connected via** sensor under the Plejd BLE device, in the Diagnostic section. It shows the name of the device that Home Assistant is currently connected to the mesh through. If the connection sensor is off, there is no connection. See also the list of devices and times in the diagnostics.

**Nothing works after a restart.** If the first connection fails, Plejd BLE tries again after 10, 30, 60 and 120 seconds, and after that every few minutes. After two failed attempts there is one warning in the log, with the number of devices that Home Assistant sees. If Home Assistant does not hear a single device, the problem is with the Bluetooth adapter or proxy.

If a connection is open but no longer answers, it is dropped and made again, with a warning in the log.

On the maker's installation, commands after a restart with pyplejd 0.22.0 sometimes had no effect on lights that were not the gateway, until the integration was reloaded. With pyplejd 0.22.1 it worked straight away after two restarts, through two different devices. That is why Plejd BLE moved to pyplejd 0.22.1. It now uses pyplejd 0.22.5.

**The login is rejected.** Home Assistant then asks you to log in again. You can also change the login via the three dots next to the integration, under **Reconfigure**.

**A button or light does nothing.** First check whether it works in the Plejd app on your phone, over Bluetooth, near the lights. If it does not work there, the problem is not in this integration.

**Reporting a bug.** Use the [forms](https://github.com/TheGinji/ha-plejd-ble/issues/new/choose). Attach the file from **Download diagnostics** on the integration. It contains no names, addresses, passwords or keys. It does show how many commands a device confirmed and how long that took. You get more log output like this:

```yaml
logger:
  logs:
    custom_components.plejd_ble: debug
    pyplejd: debug
```

Remove passwords, email addresses, addresses and Bluetooth addresses from anything you share.

## Limitations

- Only lights, dimmers, relays, scenes, buttons and motion sensors. Thermostats, blinds and the rotary dial are not supported. Scenes can only be activated; creating or changing them is done in the Plejd app.
- Bluetooth only. There is no fallback through the Plejd cloud: the cloud is not used to control lights.
- The integration uses the cloud API that the Plejd app also uses. We do not know whether Plejd officially supports that.
- Not at the same time as hass-plejd.
- If the device you are connected through drops out, Home Assistant needs a moment to connect through another device. That took about a second in one of our tests and about a minute in the other. The difference is probably the order in which pyplejd tries the devices: the one with the strongest signal it has ever seen first, two tries per device. In the slow test it first tried the device that was no longer reachable, about ten times. In the fast test it did not try that device at all. During that time the entities are unavailable. Your Plejd switches keep working.
- There is no availability per device. If the connection to the mesh drops, all entities become unavailable at once. You can see who exactly is unreachable from the last-seen sensors. For the device you are connected through, that is the last successful keep-alive, so it can be up to three minutes behind.
- Two commands to the same light right after each other, for example on and off within a few seconds, can lose the second one. The tile then falls back to the real state after 5 seconds.
- Everything is built on pyplejd, which is maintained by one person. We use one fixed version, and a test checks that it still fits.
- Tested on one installation, see [Quality](#quality).

## Removal

Remove the integration via **Settings → Devices & services**. The locally stored device list, with the keys, is then wiped too, as is any notice about the cloud. If you want to remove Plejd BLE completely, also remove it in HACS.

## Quality

Custom integrations have no official quality score from Home Assistant. This is what we checked ourselves:

- More than 150 automated tests (160 at the moment), with at least 95% coverage (99.3% at the moment). The workflow fails a run below 95%.
- The tests run on every change and every week, on the oldest supported version of Home Assistant (2026.10.4) and on the newest one (2026.12.2 at the time of writing). The newest version uses Home Assistant's own test plugin (pytest-homeassistant), which has a release for every Home Assistant version. The oldest version still uses the earlier test library (pytest-homeassistant-custom-component), because its last release is for 2026.10. A third job tries the upcoming beta version once the plugin has a pre-release for it, and may fail without blocking a change.
- Until 4 December 2026 every automated run used Home Assistant 2026.10.4, because the earlier test library had no newer release. Home Assistant 2026.11 itself was therefore tested on the real installation only, see below.
- [Hassfest](https://developers.home-assistant.io/blog/2020/04/16/hassfest/) and the HACS check, without exceptions. Both also run every week.
- Tests that check that the parts of pyplejd we use do not change.
- [quality_scale.yaml](custom_components/plejd_ble/quality_scale.yaml): our own assessment against the [Home Assistant Integration Quality Scale](https://www.home-assistant.io/docs/quality_scale/), rule by rule. It is not an official score. The result per level is in the table below.
- A trial on one real installation, see below.

### Quality scale

Home Assistant rates its own integrations in four levels: Bronze, Silver, Gold and Platinum. Custom integrations are not rated, so this is our own count from [quality_scale.yaml](custom_components/plejd_ble/quality_scale.yaml). A rule that does not apply to this integration counts as met, for example because it has no service actions.

| Level | Rules met | What is open |
| --- | --- | --- |
| Bronze | 19 of 20 | The pyplejd package is uploaded to PyPI by hand, without a tag per version, so it cannot be traced to its public repository. Only its maintainer can solve that |
| Silver | 10 of 10 | Nothing |
| Gold | 20 of 21 | New devices only appear after a refresh or a reload |
| Platinum | 1 of 3 | pyplejd makes its own web session, and strict type checking is not set up yet |

A level counts only when all its rules and those of the levels below are met. Because of the one open Bronze rule we do not claim a level yet.

### Tested on a real installation

The maker's installation: 31 devices, a Raspberry Pi with built-in Bluetooth, Home Assistant 2026.11 (2026.11.2, later 2026.11.3; 2026.12.0 since 4 December, 2026.12.2 since 14 December) and pyplejd 0.22.1 (0.22.3 since 14 December).

- Lights on, off and dimming from Home Assistant. The device confirms after about 1.1 seconds on average.
- The immediate tile after a command.
- Panel buttons, motion sensors and scenes, also when the scene is activated from a switch or the Plejd app.
- A restart of Home Assistant: commands to lights that are not the gateway work straight away, both with the hall light and with the stair cupboard relay as the Bluetooth entry point.
- Switching the Bluetooth entry point in the options.
- Reloading the integration after ten days with an old device list: the list was fetched fresh from the Plejd cloud, without a notice under Repairs.
- Simultaneous use with the Plejd app and a GWY-01.
- More than 30 hours without a single failed keep-alive, also at night.
- Sudden failure of the device that Home Assistant is connected through, tested twice by cutting the power of the hall light. The first time Home Assistant was back through another device after about a minute, with about ten tries on the failed device first. The second time (version 0.2.19, Home Assistant 2026.11.3, neutral wire pulled from the fitting, debug log kept) Home Assistant noticed the loss at a keep-alive and was connected through the stair cupboard relay again about a second later, without a single try on the failed device and without a notice under Repairs. Lights that are not the gateway stayed controllable afterwards, and the hall light was seen again shortly after its power came back.
- The repair notice for a long connection loss, tested twice (version 0.2.19, Home Assistant 2026.11.3) by cutting the power of the hall light for more than five minutes, with the hall light as the only device allowed as Bluetooth entry point in the options, so there was nothing to connect through. Both times Home Assistant logged its warning after about two minutes and forty-five seconds (two failed keep-alives in a row), and the notice appeared under Repairs exactly 300 seconds after the connection was lost. The second time we looked at the Repairs page in the Dutch interface: the title and text were as intended, as a warning that can be dismissed. About two seconds after the hall light advertised again, after 8 and 6 minutes without power, Home Assistant was connected again and the notice disappeared by itself. No errors in the log. During the outage pyplejd writes two warnings to the log for every round of tries, about 200 lines per hour.
- Version 0.2.17: more than six days connected through one device, without a failed keep-alive, without an unprocessable message and without a repair notice.
- The guard against unprocessable messages: an empty message from the mesh, which made pyplejd 0.22.1 fail, was caught on the real installation, twice. Only that one message was lost, and the connection kept working.
- The signal sensors and last seen.
- Version 0.2.19 on Home Assistant 2026.11.3: the options list marks the device you are connected through with 🔗, together with its measurement from the start of the connection. Fifteen minutes later, without a new connection, it showed 🔗 and a dash, while the measurements of the other devices kept changing.
- Version 0.2.20 on Home Assistant 2026.11.3: more than 30 hours connected through the same device (a DWN-02 downlight), with one connection event in the diagnostics, no failed keep-alive, no unprocessable message and no repair notice. In that time 16 commands were sent: 13 were confirmed after 1.2 seconds on average (at most 1.76), 2 changed nothing, 1 was replaced by a newer command and none went unconfirmed.
- Version 0.2.20 on Home Assistant 2026.12.0: more than six days (6 days and 14 hours at the last check) connected through the same device (a CCL-01), with one connection event in the diagnostics, no failed keep-alive, no unprocessable message and no repair notice. The Home Assistant log, checked after 20 hours, had no line from plejd_ble or pyplejd. In that time 26 commands were sent: 22 were confirmed after 1.13 seconds on average (at most 1.41), 4 changed nothing and none went unconfirmed.
- A restart of Home Assistant with a stored device list that was eleven hours old: the integration started from the stored list, and the last cloud sync still said eleven hours.
- A restart of Home Assistant (2026.12.0) with a stored device list that was more than eight days old: the list was fetched fresh from the Plejd cloud at the start, the connection was made about a second later, and there was no notice under Repairs.
- Color temperature on three lights with tunable white (version 0.2.21, pyplejd 0.22.3, Home Assistant 2026.12.2): two spots and an LED strip. Home Assistant showed the range that Plejd reports for each light (2200 to 4000 K and 2700 to 6500 K), and the value was the same as in the Plejd app every time. A change in the Plejd app showed up in Home Assistant straight away (a spot from 2200 to 3000 K, without reloading). Then the integration was switched off, the spot was set to 4000 K in the Plejd app, and the integration was switched on again: Home Assistant showed 4000 K, where it had stored 3000 K. So the value came from the light itself.
- Spots that are set to dim to warm in the Plejd app show only brightness in Home Assistant, without a color temperature.
- Version 0.2.21 with pyplejd 0.22.3 on Home Assistant 2026.12.2: more than three days (3 days and 2 hours at the last check) connected through the same device (a DWN-02-LC downlight), with one connection event in the diagnostics, no failed keep-alive, no unprocessable message and no repair notice. The connection came from a restart with a stored device list that was almost four days old, so the cloud was not needed. In that time 10 commands were sent: all 10 were confirmed after 0.49 seconds on average (at most 1.32) and none went unconfirmed. At the last check 15 of the 17 devices on mains power had been heard within the same second, the device Home Assistant is connected through had its last keep-alive a minute earlier, and the 17th, a ceiling light that has failed, was not heard at all.

**Not tested yet:**
- Relay outputs (the `switch` entity) on real hardware. They are covered by automated tests, but the maker has no device that Plejd reports as a relay. His REL-01-2P is set up as a light in the Plejd app, so it appears as a `light`. That includes the relay state after a restart, which comes from pyplejd 0.22.3.
- Version 0.2.22 with pyplejd 0.22.5 on the maker's installation. That pyplejd cleans up a dropped Bluetooth link in a new way, so the first real test is a reconnect after the link drops.
- An ESPHome proxy, sudden disconnection of the Bluetooth adapter, color temperature on other models than the spots and the LED strip tried above, and other installations.

## Support

This project is free (MIT). If you want to support the maker, you can do so via [Ko-fi](https://ko-fi.com/theginji).

## License and credits

MIT, see [LICENSE](LICENSE).

- [pyplejd](https://github.com/thomasloven/pyplejd) and [hass-plejd](https://github.com/thomasloven/hass-plejd) by Thomas Lovén (MIT). Without his work this would not exist.
- The community that worked out the Plejd protocol, as mentioned in the hass-plejd README.
- The icon is an original design. Only the color resembles Plejd's.
- Made with the help of Claude (Anthropic).
