# Hi, I’m Zane

I build the Linux desktop tools I wish existed and contribute fixes to open-source projects. I like bugs you can see but can’t immediately explain, like [a small screenshot selection that captured the entire desktop](https://github.com/flameshot-org/flameshot/pull/5104).

## What I can help with

| Area | Skills and examples |
| --- | --- |
| Desktop applications | C++, Qt Quick, QML, JavaScript, interface animation, GLSL shaders and multilingual interfaces |
| Linux integration | Omarchy, Hyprland, systemd, hardware monitoring and desktop plugins |
| Automation and tooling | Python, shell scripting, CMake, [command-line interfaces](https://github.com/ZaneRamseyGP/omarchy-settings/blob/main/src/cli.cpp) and JSON output |
| Debugging and testing | [Automated tests](https://github.com/ZaneRamseyGP/omarchy-settings/tree/main/tests), sanitizer diagnostics, pixel comparisons, network stalls and regression testing |
| Technical communication | Reproducible bug reports, installation guides, captioned walkthroughs and transcripts |

## How I contribute with AI

I plan to use **GPT-6.3 Astra** as my primary coding assistant. I can use it to trace unfamiliar code, turn a screen recording into steps to reproduce a bug, compare fixes, draft patches and write regression tests.

I’m responsible for what I submit. My goal is to make each change easy to review by explaining what broke, why the fix works, what I tested locally and what still needs checking. If a bug depends on hardware I don’t have, I’ll say so and include a way for someone who does to verify the fix.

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
