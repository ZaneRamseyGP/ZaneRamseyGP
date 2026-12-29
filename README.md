![Zane Ramsey. The work starts after the demo. Linux desktop tools and upstream fixes that come with tests.](assets/profile-banner.svg)

I’m Zane, a software developer in Cincinnati. I build desktop tools for Omarchy and contribute upstream on Linux and Apple Silicon. I like bugs that take a little digging to reproduce, especially when the fix can go back to the project everyone uses.

## Upstream work

| Project | What I changed and how I checked it |
| --- | --- |
| **Omarchy MLX** | Restored the sliding-window state when loading Q4 and Q8 prompt caches. All **128 saved-cache continuations** matched the live cache in a CPU fixture. [Merged patch](https://github.com/joshuaswarren/omarchy-mlx/pull/3116) |
| **go-yaml** | Changed how the scanner queues tokens for large flow collections. On a single-line JSON fixture with 40,000 records, median peak memory fell from **722 to 350 MiB** and the output hashes matched. [Open proposal](https://github.com/yaml/go-yaml/pull/551) |
| **Waybar** | Skipped Sway tree refreshes for irrelevant window-title events. In five paired runs, **180 background title changes produced zero unnecessary updates** while all 180 foreground changes still made it through. [Open proposal](https://github.com/Alexays/Waybar/pull/5568) |
| **Omarchy Speedtest** | Stalled one upload on a loopback server to check that the seven ready connections could still measure. The reported bytes matched the server’s payload count. [Merged patch](https://github.com/omacom/omarchy-speedtest/pull/18) |

[Browse my upstream pull requests](https://github.com/search?q=is%3Apr+author%3AZaneRamseyGP+-user%3AZaneRamseyGP&type=pullrequests)

## Tools I build and use

- **Omarchy Control Center** is a QML top-bar panel for Wi-Fi, audio, and brightness. One corner stays pinned as it unfolds, and a second click reverses the animation from wherever it is. [Demo and source](https://github.com/ZaneRamseyGP/omarchy-control-center)
- **Omarchy Settings** is a native C++ and Qt Quick app that lets you search controls and preview themes and window layouts before applying them. [Source](https://github.com/ZaneRamseyGP/omarchy-settings) · [Captioned tutorials](https://zaneramseygp.github.io/omarchy-settings/)
- **Opensky for Omarchy** adapts the app for Apple Silicon with on-device speech and a Wayland panel that shows what the agent is doing. [Fork and feature guide](https://github.com/ZaneRamseyGP/opensky/tree/opensky-local)

I work with GPT Astra and take responsibility for what I submit. A trace, a failing test, or a small repro is a good way to get me into an issue thread. [Find me on X](https://x.com/ZaneRamseyGP)
