![Zane Ramsey, open-source developer. A riverboat passes the Cincinnati skyline at dusk.](assets/cincinnati.svg)

I build desktop tools for Omarchy and contribute to the open-source projects I use. I’m especially drawn to performance problems that hide in everyday interactions, like a background window changing its title and prompting Waybar to query the entire window tree.

## Selected contributions

- **Omarchy MLX** restored quantized sliding-window prompt caches. Across 128 reloads in a CPU fixture, every continuation matched the live cache after the fix. [Merged PR](https://github.com/joshuaswarren/omarchy-mlx/pull/3116)
- **go-yaml** proposed a scanner queue change that reduced median peak memory from 722 to 350 MiB when scanning a single-line JSON fixture with 40,000 records. The output hashes matched. [Open PR](https://github.com/yaml/go-yaml/pull/551)
- **Waybar** proposed skipping unnecessary Sway tree queries. In five paired runs, 180 background title changes produced zero label updates while all foreground changes still appeared. [Open PR](https://github.com/Alexays/Waybar/pull/5568)

[All upstream pull requests](https://github.com/search?q=is%3Apr+author%3AZaneRamseyGP+-user%3AZaneRamseyGP&type=pullrequests)

## Projects

- **Omarchy Settings** is a native C++ and Qt Quick app for searching system settings and previewing themes and window layouts. [Repository](https://github.com/ZaneRamseyGP/omarchy-settings)
- **Omarchy Control Center** is a QML panel for Wi-Fi, audio, brightness, and system controls. [Repository and demo](https://github.com/ZaneRamseyGP/omarchy-control-center)
- **Opensky for Omarchy** adds on-device speech and a Wayland companion panel. [Project fork](https://github.com/ZaneRamseyGP/opensky/tree/opensky-local)

[Find me on X](https://x.com/ZaneRamseyGP)
