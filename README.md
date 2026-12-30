![Zane Ramsey, open-source developer. A riverboat passes the Cincinnati skyline at dusk.](assets/cincinnati.svg)

I build open-source software for Linux and local AI. I want people to have more control over the tools they depend on, from how their desktop works to where their data gets processed.

## Research direction

**How would we design developer tools if we built them for AI agents from day one?**

That question drives my research on **Grove** and **Canopy**. When I evaluate a coding agent, I look at the cost of getting a change through testing and review. A cheap model can get expensive when the same patch takes five attempts.

[My thinking on AI coding tools](https://x.com/ZaneRamseyGP/status/2137884188728525225)

## Open-source contributions

- **Omarchy MLX** · I fixed a bug that caused generation to fail after reloading a quantized prompt cache. In a CPU test, all 128 reloads produced the same results as the live cache. [Merged fix](https://github.com/joshuaswarren/omarchy-mlx/pull/3116)
- **go-yaml** · My proposed change to the scanner cut median peak memory from **722 to 350 MiB** on 40,000 JSON records in a single line. The output was identical. [Patch and benchmarks](https://github.com/yaml/go-yaml/pull/551)
- **Waybar** · I traced unnecessary work on the Linux desktop to title changes in background windows. In local tests, my patch eliminated all 180 redundant updates while preserving all 180 foreground updates. [Proposal and test results](https://github.com/Alexays/Waybar/pull/5568)

[Browse my upstream pull requests](https://github.com/search?q=is%3Apr+author%3AZaneRamseyGP+-user%3AZaneRamseyGP&type=pullrequests)

## Desktop projects

**Omarchy Settings** lets people preview a new theme or window layout before changing their desktop. I built the native app in C++ and Qt Quick and published six captioned walkthroughs. [Source](https://github.com/ZaneRamseyGP/omarchy-settings) · [Tutorials](https://zaneramseygp.github.io/omarchy-settings/)

**Omarchy Control Center** puts everyday controls in one panel. Click halfway through the opening animation and the panel folds back from that exact point. [Watch the demo](https://github.com/ZaneRamseyGP/omarchy-control-center#readme)

**Opensky for Omarchy** explores how a voice-driven assistant fits into a Linux desktop. My fork processes speech on-device and shows the agent’s activity in a Wayland panel. [Explore the fork](https://github.com/ZaneRamseyGP/opensky/tree/opensky-local)

I’m always glad to hear from maintainers working on local AI, developer tools, or Linux performance. [Connect with me on X](https://x.com/ZaneRamseyGP)
