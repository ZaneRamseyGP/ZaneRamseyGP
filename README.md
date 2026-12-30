![Zane Ramsey, open-source developer. Evening falls over the Cincinnati riverfront.](assets/riverfront.svg)

I’m Zane, a developer in Cincinnati. I build tools for the Linux desktop, contribute fixes upstream and study how coding agents use developer tools.

## Who is the test runner for?

When a test fails, I skim the logs for the line that explains why. We’ve given coding agents much the same job. What if we designed the test runner for them from the start? Could it return just enough context to get the next edit right?

I’d judge that idea by **what it costs to get one change through tests and review**. A model that looks cheap on the first try can get expensive by the fifth.

[More on how I evaluate coding agents](https://x.com/ZaneRamseyGP/status/2137884188728525225)

## When should Waybar do nothing?

A window on another workspace changes its title. Should the bar on my screen ask Sway for the entire window tree?

I tried it 180 times, switched to that workspace and ran the same test again. My patch took background updates from **180 to zero**. With the window in focus, all 180 updates still came through.

![Waybar window updates before and after the patch. Background updates fell from 180 to zero. All 180 foreground updates remained.](assets/window-trace.svg)

<details>
<summary><b>See what changed in Waybar</b></summary>

I proposed skipping the Sway tree query when a title change can’t affect the active window label. In five paired runs under headless Sway, the median background update count fell from 180 to zero. I also checked that a workspace label configured to show background titles still followed them.

[Read the patch and test setup](https://github.com/Alexays/Waybar/pull/5568)

</details>

<details>
<summary><b>go-yaml</b> · Why did one line of JSON take 722 MiB to scan?</summary>

A colon at the end can turn a whole collection into a key. While the scanner waited to find out, it kept copying pending tokens into larger arrays.

I proposed setting aside full blocks of 256 tokens. The scanner can still hold the entire collection, but it avoids repeatedly copying it. On 40,000 records, median peak memory fell from **722 to 350 MiB** across five alternating runs. Every output hash matched.

[Read the scanner proposal](https://github.com/yaml/go-yaml/pull/551)

</details>

<details>
<summary><b>Omarchy MLX</b> · Can a model pick up exactly where it left off?</summary>

Generation could stop after a quantized sliding-window prompt cache was reloaded. To check my fix, I compared what the model generated next against the continuation from a live cache. **All 128 reloads matched** in the CPU test.

[Read the merged fix](https://github.com/joshuaswarren/omarchy-mlx/pull/3116)

</details>

[All upstream contributions](https://github.com/search?q=is%3Apr+author%3AZaneRamseyGP+-user%3AZaneRamseyGP&type=pullrequests)

## On my desktop

I want to see how my windows will tile before I commit to a layout. That’s why [Omarchy Settings](https://github.com/ZaneRamseyGP/omarchy-settings) lets you preview layouts and themes right where you choose them.

[![Omarchy Settings showing the Tokyo Night theme and window layout previews. Open the tutorials.](assets/after-hours.svg)](https://zaneramseygp.github.io/omarchy-settings/)

Try closing [Control Center](https://github.com/ZaneRamseyGP/omarchy-control-center) halfway through opening it. [Watch the panel reverse direction](https://github.com/user-attachments/assets/c8aa8817-2920-4459-9a6b-e4dd9fd15eab) from the exact point you interrupted it.

I’m also working on [Opensky for Omarchy](https://github.com/ZaneRamseyGP/opensky/tree/opensky-local), a fork that brings on-device speech to a Wayland panel.

---

Know a project with a performance problem you can feel but haven’t pinned down yet? [Send me the issue on X.](https://x.com/ZaneRamseyGP)
