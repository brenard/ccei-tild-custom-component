# CCEI Tild integration for Home Assistant

This repository provides a Home Assistant integration for the CCEI Tild pool box. It lets you
retrieve the current state of the Tild box (water temperature, light, filtration, etc.), control it
(turn filtration/auxiliary/light on or off, change color or intensity), and edit its programming
schedules.

It is initially based on [Ricky_D](https://forum.hacf.fr/u/Ricky_D)'s work reversing the protocol
between the [smartphone app](https://play.google.com/store/apps/details?id=com.ccei.tild) and the
device, before I taked care about this project to make it a real and complete Home-Assistant
integration. Thanks to him!

**Note:** This integration started on [the HACF forum](https://forum.hacf.fr/t/tild-piscine/22627).

## Installation

### Home Assistant Marketplace (formerly HACS)

Starting with Home Assistant 2026.11, the Marketplace is built into Home Assistant and replaces
standalone HACS installation workflows (existing custom repositories and updates remain supported).

1. Open **Settings > Marketplace** (or add the custom repository `brenard/ccei-tild-custom-component`
   via *Add from link* if it is not yet listed in the catalog).
2. Install **CCEI Tild** and restart Home Assistant if prompted.
3. Go to **Settings > Devices & services**, click **+ Add integration**, and select **CCEI Tild**.

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=ccei_tild)

If you still run an older setup using HACS directly:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=brenard&repository=ccei-tild-custom-component&category=integration)

### Manually

Copy the `custom_components/ccei_tild` directory into your Home Assistant `custom_components`
folder (next to `configuration.yaml`, creating `custom_components` if needed) and restart Home
Assistant. Then add **CCEI Tild** from **Settings > Devices & services**.

## Run development environment

A development environment is provided with this integration if you want to contribute. The `manage`
script at the root of the repository permit to create and start a Home Assistant docker container
with a pre-installation of this integration (linked to sources).

To create and start the container, just run the command `./manage start`. The container logs will
be show on console and you can access to Home Assistant web interface on
[http://localhost:8123](http://localhost:8123). On first start, you need to follow the
initialization process of the Home Assistant instance as on a regular installation.

A fake Tild server is also provide to emulate a Tild box. This fake server is running and listening
inside the Home-Assistant container (`0.0.0.0:30302`). As a regular Tild box, it's could be
automatically discovered when you add the integration, or you could enter the `127.0.0.1` IP address
(or `localhost`) in the configuration dialog.

**Note:** You can disable it by setting `USE_FAKE_TILD=0` in the `manage` script.

Futhermore, the `manage analyse-tild-state-data` command is provided to help to analyse raw status
data retrieved from Tild box:

```
usage: analyse-tild-state-data [-h] [-M] [-F] data [data ...]

positional arguments:
  data

options:
  -h, --help      show this help message and exit
  -M, --markdown  Format output in Markdown
  -F, --forum     Format output for the forum
```

## Debugging

To enable debug log, edit the `configuration.yaml` file and locate the `logger` block. If it does not
exists, add it with the following content :

```yaml
logger:
  default: warn
  logs:
    custom_components.ccei_tild: debug
```

Don't forget to restart Home Assistant after.
