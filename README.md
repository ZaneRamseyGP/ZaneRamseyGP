![Zane Ramsey, open-source developer. Day turns to night over the Cincinnati riverfront.](assets/riverfront.svg)

I build open-source software for Linux and local AI. I want people to have more control over how their computers work and where their data gets processed.

## <img src="assets/grove.svg" width="24" alt=""> Grove &amp; Canopy

**How would we design developer tools if we built them for AI agents from day one?**

That question drives my research on Grove and Canopy. I look at the cost of getting a change through testing and review. A cheap model gets expensive when the same patch takes five attempts.

![A change moves through build, test, and review. Failed tests send it back for another attempt.](assets/experiment.svg)

[How I evaluate coding agents ↗](https://x.com/ZaneRamseyGP/status/2137884188728525225)

## <img src="assets/merge.svg" width="24" alt=""> Upstream contributions

![MLX matched 128 of 128 reloads. In benchmarks, go-yaml peak memory fell from 722 to 350 MiB and Waybar background updates fell from 180 to zero.](assets/results.svg)

- **Omarchy MLX** · Fixed a bug that stopped generation after reloading a quantized prompt cache. [Merged patch](https://github.com/joshuaswarren/omarchy-mlx/pull/3116)
- **go-yaml** · Changed how the scanner queues tokens for large collections. [Proposed patch](https://github.com/yaml/go-yaml/pull/551)
- **Waybar** · Skipped unnecessary Sway queries when background windows changed titles. [Proposed patch](https://github.com/Alexays/Waybar/pull/5568)

<details>
<summary>How I tested these changes</summary>

In a CPU fixture, all 128 MLX reloads produced the same continuation as the live cache. For go-yaml, I compared median peak memory over five alternating runs on a single line of JSON containing 40,000 records. The output hashes matched. For Waybar, I ran five paired tests and verified that all 180 foreground changes still appeared.

</details>

[All upstream pull requests ↗](https://github.com/search?q=is%3Apr+author%3AZaneRamseyGP+-user%3AZaneRamseyGP&type=pullrequests)

## <img src="assets/desktop.svg" width="24" alt=""> Desktop projects

![Animated illustrations of a tiling layout, the unfolding control panel, and a voice waveform.](assets/workbench.svg)

**[Omarchy Settings](https://github.com/ZaneRamseyGP/omarchy-settings)** · Preview themes and window layouts in a native Qt Quick app. [Tutorials](https://zaneramseygp.github.io/omarchy-settings/)

**[Control Center](https://github.com/ZaneRamseyGP/omarchy-control-center)** · A panel for Wi-Fi, audio, and brightness that reverses mid-animation. [Watch the demo](https://github.com/user-attachments/assets/c8aa8817-2920-4459-9a6b-e4dd9fd15eab)

**[Opensky for Omarchy](https://github.com/ZaneRamseyGP/opensky/tree/opensky-local)** · My fork brings on-device speech and a Wayland companion panel to the Linux desktop.

---

I’m always glad to hear from maintainers working on Linux, local AI, or developer tools. [Connect on X ↗](https://x.com/ZaneRamseyGP)
