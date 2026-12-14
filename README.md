# Hi, I’m Zane

I build Linux desktop tools for [Omarchy](https://omarchy.org/). I’m interested in how much you can do without leaving your workspace, from changing a window layout to figuring out why your laptop feels slow.

## [Omarchy Settings](https://github.com/ZaneRamseyGP/omarchy-settings)

A native settings app built with **C++ and Qt Quick**. Search for a control, preview a theme, or compare window layouts before choosing one. The interface is available in English, Danish, and Arabic.

[![Omarchy Settings showing the Everyday window layout](https://raw.githubusercontent.com/ZaneRamseyGP/omarchy-settings/main/docs/overview.png)](https://zaneramseygp.github.io/omarchy-settings/)

[Watch the six captioned tutorials](https://zaneramseygp.github.io/omarchy-settings/) · [Read the transcripts](https://github.com/ZaneRamseyGP/omarchy-settings/tree/main/docs/tutorials) · [Browse the source](https://github.com/ZaneRamseyGP/omarchy-settings)

## Upstream contributions

I work on Linux desktop bugs that are easy to miss on a single machine. These pull requests include the reproduction steps and test results.

| Project | What went wrong | How I checked the fix |
| --- | --- | --- |
| [Flameshot #5104](https://github.com/flameshot-org/flameshot/pull/5104) | At 2× scaling, an 80×60 crop returned the whole desktop. | Compared exported pixels with a patterned screen at six scale factors. |
| [Waybar #5563](https://github.com/Alexays/Waybar/pull/5563) | Converting the one-time update interval to nanoseconds overflowed a signed integer. | Reproduced it with a sanitizer and counted updates before and after a signal. |
| [Omarchy Speedtest #18](https://github.com/omacom/omarchy-speedtest/pull/18) | One stalled upload could discard measurements from seven ready connections. | Stalled a local server during warm-up and compared the reported totals with the bytes received. |

[Browse open proposals](https://github.com/search?type=pullrequests&q=is%3Apr+author%3AZaneRamseyGP+is%3Aopen)

## Two tools for the top bar

**[Control Center](https://github.com/ZaneRamseyGP/omarchy-control-center)** puts Wi-Fi, audio, brightness, and USB link speeds in one panel. My favorite detail is the opening motion. Click halfway through and the panel folds back up from that exact point. [Watch the 37-second walkthrough](https://github.com/ZaneRamseyGP/omarchy-control-center#readme).

**[System Health](https://github.com/ZaneRamseyGP/omarchy-health)** is a Python widget for checking memory pressure, CPU temperature, disk space, and failed services. It stops sampling when you close it. Missing readings appear as a dash so you can tell them apart from a real zero. [See how each reading is calculated and how to run the tests](https://github.com/ZaneRamseyGP/omarchy-health#readme).

## Feedback

These are independent community projects. If something behaves differently on your machine, open an issue in the project’s repository. Your Omarchy version, what you tried, and what happened will help me reproduce it.
