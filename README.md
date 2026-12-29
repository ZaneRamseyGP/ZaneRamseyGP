![Zane Ramsey. The work starts after the demo. I build for Omarchy and run AI on my M1 Max.](assets/profile-banner.svg)

I’m Zane, a software and web developer in Cincinnati. A lot of my projects start with one thing I wish my computer did better. That’s how I ended up building desktop tools for Omarchy and testing what local AI can do on my M1 Max.

[Find me on X](https://x.com/ZaneRamseyGP) · [See my merged pull requests](https://github.com/search?q=is%3Apr+is%3Amerged+author%3AZaneRamseyGP&type=pullrequests)

## What I’m building

### Omarchy Control Center

I wanted one button for Wi-Fi, audio, and brightness. I ended up spending more time on how the panel opens than on where the buttons go. One corner stays pinned to the top bar while the panel unfolds. Click again halfway through and it folds back from that point.

[Watch the 37-second demo](https://github.com/user-attachments/assets/c8aa8817-2920-4459-9a6b-e4dd9fd15eab) · [Source and installation](https://github.com/ZaneRamseyGP/omarchy-control-center)

- **Omarchy Settings** is a C++ and Qt Quick app for finding desktop settings and seeing how a theme or window layout will look before you apply it. [Source](https://github.com/ZaneRamseyGP/omarchy-settings) · [Captioned tutorials](https://zaneramseygp.github.io/omarchy-settings/)
- **System Health** shows memory pressure, CPU temperature, disk space, and failed services. Close the panel and it stops sampling. [Source](https://github.com/ZaneRamseyGP/omarchy-health)

## Local AI on my Mac

I like being able to speak to an app without sending my voice off the machine. In my Omarchy adaptation of Opensky, speech runs on-device and a Wayland panel shows what the agent is doing. [Opensky fork and feature guide](https://github.com/ZaneRamseyGP/opensky/tree/opensky-local)

I’ve also sent fixes to Omarchy MLX for two things that matter on a machine with finite memory. Chat stays usable when there isn’t room to grow the context, and resuming from a quantized prompt cache restores the right sliding-window state. [Memory-pressure fix](https://github.com/joshuaswarren/omarchy-mlx/pull/3099) · [Prompt-cache fix](https://github.com/joshuaswarren/omarchy-mlx/pull/3116)

## How I work on a fix

For an Omarchy Speedtest bug, I made one upload stall on purpose and checked whether the other connections could still produce a measurement. I try to give reviewers that same starting point on other fixes so they can see the bug and run the check themselves. [Merged Speedtest patch and test notes](https://github.com/omacom/omarchy-speedtest/pull/18)

I work with GPT Astra. I decide what’s ready to submit, report what I tested, and say where I still need another machine or another pair of eyes.
