![Zane Ramsey. The work starts after the demo. Omarchy, local AI, and the fixes that keep both running.](assets/profile-banner.svg)

I’m Zane, a follower of Jesus, a husband, and a software and web developer in Cincinnati. I build small tools for the computers I use, test AI on hardware I can get my hands on, and send fixes upstream when I find a problem worth solving.

[Follow my experiments on X](https://x.com/ZaneRamseyGP) · [Browse my merged pull requests](https://github.com/search?q=is%3Apr+is%3Amerged+author%3AZaneRamseyGP&type=pullrequests)

## Things I built for my own desktop

### Omarchy Control Center

I wanted one button for Wi-Fi, audio, brightness, and the other controls I use all day. I ended up spending the most time on the half second it takes to open. The panel unfurls like a sheet of glass, and a second click reverses the motion from wherever it is.

[Source and installation](https://github.com/ZaneRamseyGP/omarchy-control-center) · [37-second walkthrough](https://github.com/user-attachments/assets/c8aa8817-2920-4459-9a6b-e4dd9fd15eab) · [The original X demo](https://x.com/ZaneRamseyGP/status/2132237634843869570)

- **Omarchy Settings** is a native C++ and Qt Quick app for searching settings and previewing themes and window layouts before applying them. [Source](https://github.com/ZaneRamseyGP/omarchy-settings) · [Six captioned tutorials](https://zaneramseygp.github.io/omarchy-settings/)
- **System Health** puts memory pressure, CPU temperature, disk space, and failed services a click away. It stops sampling when the panel closes. [Source](https://github.com/ZaneRamseyGP/omarchy-health)

## Local AI on real hardware

I’m interested in what makes an agent useful on the machine I already own. Can I keep speech on-device? Can I see what the agent is doing? What happens when the machine runs out of memory?

- **Opensky for Omarchy** adapts Opensky for Apple Silicon with on-device speech and a Wayland companion panel. [Fork and feature guide](https://github.com/ZaneRamseyGP/opensky/tree/opensky-local)
- **Omarchy MLX** now keeps chat usable when memory pressure prevents context growth, and restores the correct sliding-window state when resuming quantized prompt caches. [Memory-pressure fix](https://github.com/joshuaswarren/omarchy-mlx/pull/3099) · [Prompt-cache fix](https://github.com/joshuaswarren/omarchy-mlx/pull/3116)

## How I check the work

A demo gets me interested. A test I can run again tells me whether the change holds up. For Omarchy Speedtest, I stalled one upload during setup and checked that the ready connections could still produce a measurement. [Merged patch and test notes](https://github.com/omacom/omarchy-speedtest/pull/18)

I work with GPT Astra and take responsibility for what I submit. My usual handoff is a way to reproduce the problem, a test that exercises the fix, and a note about anything I couldn’t verify.

[On maintaining software after the demo](https://x.com/ZaneRamseyGP/status/2137643036095959171) · [On measuring agents by the work that survives review](https://x.com/ZaneRamseyGP/status/2137884188728525225)
