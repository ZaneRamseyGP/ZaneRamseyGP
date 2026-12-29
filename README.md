![Zane Ramsey. Make the machine feel like yours. Linux desktop, local AI, and open source.](assets/profile-banner.svg)

I build tools for people who like to make their computers their own. Most of my work starts on the Linux desktop and follows the problem wherever it leads.

## Start here

### Omarchy Settings

A native settings app for Omarchy, built in C++ and Qt Quick. Search for a control, preview a theme, or compare window layouts before picking one. The interface supports English, Danish, and Arabic.

[Source and installation](https://github.com/ZaneRamseyGP/omarchy-settings) · [Six captioned walkthroughs](https://zaneramseygp.github.io/omarchy-settings/)

<a href="https://zaneramseygp.github.io/omarchy-settings/"><img src="https://raw.githubusercontent.com/ZaneRamseyGP/omarchy-settings/main/docs/overview.png" width="560" alt="Omarchy Settings previewing the Everyday window layout"></a>

## On my desktop

- **Control Center** unfolds from the top bar with Wi-Fi, audio, brightness, and USB link speeds. The panel reverses mid-animation when you click again. [Watch the walkthrough](https://github.com/ZaneRamseyGP/omarchy-control-center#readme)
- **System Health** puts memory pressure, CPU temperature, disk space, and failed services a click away. It stops sampling when you close it. [See how it works](https://github.com/ZaneRamseyGP/omarchy-health)
- **Opensky for Omarchy** is my adaptation of Opensky for Apple Silicon, with on-device speech and a Wayland companion panel. [Explore the fork](https://github.com/ZaneRamseyGP/opensky/tree/opensky-local)

## Upstream fixes

- **Omarchy MLX** can resume from quantized prompt caches with the right sliding-window state. [Merged PR](https://github.com/joshuaswarren/omarchy-mlx/pull/3116)
- **Omarchy MLX** keeps chat usable when memory pressure prevents the context from growing. [Merged PR](https://github.com/joshuaswarren/omarchy-mlx/pull/3099)
- **Omarchy Speedtest** can finish measuring on ready connections when one upload stalls during setup. [Merged PR](https://github.com/omacom/omarchy-speedtest/pull/18)

[See all merged pull requests](https://github.com/search?q=is%3Apr+is%3Amerged+author%3AZaneRamseyGP&type=pullrequests)

I work with GPT Astra and take responsibility for what I submit. For fixes, I try to leave a test someone else can run.
