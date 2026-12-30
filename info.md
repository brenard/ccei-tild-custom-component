This integration connects Home Assistant to the CCEI Tild pool box to monitor status (water
temperature, light, filtration, etc.), control outputs (filtration, auxiliary, light, color,
intensity), and update programming schedules.

## Installation

1. Install **CCEI Tild** via the Home Assistant **Marketplace** (built-in since 2026.11; add
   `brenard/ccei-tild-custom-component` as a custom repository if needed).

2. In Home Assistant, go to **Settings > Devices & services**, click **+ Add integration**, and
   search for **CCEI Tild**.

## Configuration

During setup, the integration attempts to discover your Tild box using the same discovery method
as the mobile app. If detected, confirm the details; otherwise enter:

- The name of your Tild box (used to identify the device in Home Assistant)

- The IP address or hostname of the Tild box

- The refresh interval (default: 5 minutes)

**Note:** Use a static IP address or a DHCP reservation so the integration does not need to be
reconfigured after an address change.

## Credits

Originally based on [Ricky_D](https://forum.hacf.fr/u/Ricky_D)'s protocol reverse-engineering for
the [smartphone app](https://play.google.com/store/apps/details?id=com.ccei.tild).

Initial custom integration structure was inspired by [tetienne](https://github.com/tetienne)'s
[Veolia integration](https://github.com/tetienne/veolia-custom-component) and
[oncleben31](https://github.com/oncleben31)'s
[Cookiecutter template](https://github.com/oncleben31/cookiecutter-homeassistant-custom-component).
