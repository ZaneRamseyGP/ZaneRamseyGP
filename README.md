# Hi, I’m Zane

I build software with **GPT Astra** as my primary coding partner. I’m interested in the whole trip from “could this work?” to a change someone else can run, review and maintain.

I bring the problem, set priorities and decide what’s ready to submit. Astra can take on substantial engineering work, from tracing a request across an unfamiliar codebase to implementing a feature across the interface, API and database, then running tests and iterating on failures.

## What we can take on together

These are projects I’m open to tackling with Astra. You’ll find examples of work I’ve already shipped or proposed below.

| Area | What I can help deliver |
| --- | --- |
| Web and mobile | Responsive React and TypeScript apps, accessible interfaces, mobile prototypes and browser tests |
| Backend and databases | Python, Go or Node.js services, REST APIs, authentication, PostgreSQL migrations and query tuning |
| AI applications | Document search with source citations, tool integrations, agent workflows and evaluations built from real examples |
| Data and automation | Scripts that replace repetitive work, data imports, validation, dashboards and scheduled reports |
| Desktop and systems | C++, Rust, Qt Quick, QML, Linux integrations, command-line tools and performance profiling |
| Developer infrastructure | Docker environments, GitHub Actions, build automation, release checks and rollback plans |
| Maintenance and testing | Dependency upgrades, refactoring, regression tests, code review and debugging from logs or screen recordings |
| Design and documentation | Interactive prototypes, motion design, architecture diagrams, API guides and captioned walkthroughs |

## What you can expect from me

I take responsibility for what I submit. For a larger change, I’ll start by agreeing on what success looks like and identifying the smallest useful version we can test. I’ll follow the project’s AI contribution policy and explain where Astra helped.

For a bug fix, I want a reviewer to be able to reproduce the failure, run the same check after the patch and see what changed. I’ll distinguish tests I ran from checks that still need another machine, service or pair of eyes.

**Have an issue in mind?** A link, a short description of what you expected and an example of what happened are enough to start a conversation.

## Selected work

### [Omarchy Settings](https://github.com/ZaneRamseyGP/omarchy-settings)

A native settings app built with **C++ and Qt Quick**. Search for a control, preview a theme, or compare window layouts before choosing one. The interface is available in English, Danish, and Arabic.

[![Omarchy Settings showing the Everyday window layout](https://raw.githubusercontent.com/ZaneRamseyGP/omarchy-settings/main/docs/overview.png)](https://zaneramseygp.github.io/omarchy-settings/)

[Watch the six captioned tutorials](https://zaneramseygp.github.io/omarchy-settings/) · [Read the transcripts](https://github.com/ZaneRamseyGP/omarchy-settings/tree/main/docs/tutorials) · [Browse the source](https://github.com/ZaneRamseyGP/omarchy-settings)

### Upstream contributions

I use repeatable tests to track down bugs in desktop tools and the libraries behind them. Each pull request links the change to a way to reproduce it.

| Project | What went wrong | How I checked the fix |
| --- | --- | --- |
| [go-yaml #551](https://github.com/yaml/go-yaml/pull/551) | The scanner repeatedly copied queued tokens while reading large JSON files. | On a single line of JSON with 40,000 records, median peak memory fell from 722 to 350 MiB with identical output. |
| [esbuild #4692](https://github.com/evanw/esbuild/pull/4692) | Reading a source map could drop the last directory or hostname from `sourceRoot`. | Checked 336 conversions. The patch corrected 144 paths and preserved the other map fields. |
| [Waybar #5568](https://github.com/Alexays/Waybar/pull/5568) | A background window changing its title kept refreshing the focused window label. | Across five paired runs, 180 background changes triggered zero label updates. All 180 foreground changes still appeared in each run. |
| [Flameshot #5104](https://github.com/flameshot-org/flameshot/pull/5104) | At 2× scaling, an 80×60 crop returned the whole desktop. | Compared exported pixels with a patterned screen at six scale factors. |
| [Bubbles #1135](https://github.com/charmbracelet/bubbles/pull/1135) | Searching wrapped text could leave the selected match offscreen. | Checked 100,000 generated layouts with different widths, borders, gutters and scroll positions. |
| [Waybar #5563](https://github.com/Alexays/Waybar/pull/5563) | Converting the one-time update interval to nanoseconds overflowed a signed integer. | Reproduced it with a sanitizer and counted updates before and after a signal. |
| [Omarchy Speedtest #18](https://github.com/omacom/omarchy-speedtest/pull/18) | One stalled upload could discard measurements from seven ready connections. | Stalled a local server during warm-up and compared the reported totals with the bytes received. |

[Browse open proposals](https://github.com/search?type=pullrequests&q=is%3Apr+author%3AZaneRamseyGP+is%3Aopen)

### Two tools for the top bar

**[Control Center](https://github.com/ZaneRamseyGP/omarchy-control-center)** puts Wi-Fi, audio, brightness, and USB link speeds in one panel. My favorite detail is the opening motion. Click halfway through and the panel folds back up from that exact point. [Watch the 37-second walkthrough](https://github.com/ZaneRamseyGP/omarchy-control-center#readme).

**[System Health](https://github.com/ZaneRamseyGP/omarchy-health)** is a Python widget for checking memory pressure, CPU temperature, disk space, and failed services. It stops sampling when you close it. Missing readings appear as a dash so you can tell them apart from a real zero. [See how each reading is calculated and how to run the tests](https://github.com/ZaneRamseyGP/omarchy-health#readme).

### Feedback

These are independent community projects. If something behaves differently on your machine, open an issue in the project’s repository. Your Omarchy version, what you tried, and what happened will help me reproduce it.
