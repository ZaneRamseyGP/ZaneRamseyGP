<h1>Zane Ramsey</h1>

<a href="https://zaneramseygp.github.io/ZaneRamseyGP/">Return to the illustrated profile</a>

<p>Software and web developer in Cincinnati, Ohio. I build tools for Linux and work on ways to run AI on your own computer.</p>

<h2>Independent desktop projects</h2>

<p><strong><a href="https://github.com/ZaneRamseyGP/omarchy-settings">Omarchy Settings</a></strong><br>Try a new look without changing your whole desktop. I built a preview that stays inside the app until you choose to apply it.</p>

<p><strong><a href="https://github.com/ZaneRamseyGP/omarchy-control-center">Control Center</a></strong><br>I wanted a sheet of paper that moved like liquid. Close the panel halfway through opening it and it changes direction right there.</p>

<p><strong><a href="https://github.com/ZaneRamseyGP/omarchy-health">System Health</a></strong><br>A missing reading is different from zero. My desktop monitor leaves a gap in the graph when a sensor has nothing to report.</p>

<a href="https://zaneramseygp.github.io/omarchy-settings/">Watch the Settings tutorials</a> · <a href="https://github.com/user-attachments/assets/c8aa8817-2920-4459-9a6b-e4dd9fd15eab">Watch Control Center in use</a>

<p>My <a href="https://github.com/ZaneRamseyGP/opensky/tree/opensky-local">unofficial Opensky fork</a> adds on-device speech and a Wayland panel.</p>

<h2>Research interests</h2><p>I’m interested in how language design and compilers affect developer tools, how AI agents use those tools, and how operating systems support AI running on one computer or across several.</p>

<h2>What does a fix cost?</h2><p>If an AI tool takes five tries to fix a bug, I count all five. I’m exploring whether a clearer error message can help it get the next edit right. Four tries at 25 cents each cost a dollar. That’s an illustrative example. I’d also count what it costs to test and review the result.</p>

<a href="https://x.com/ZaneRamseyGP/status/2137884188728525225">Read my notes on evaluating AI tools</a>

<h2>Open source</h2><p>A faster program is only useful if you can still trust the answer. Here’s how I checked three changes I sent to other open-source projects.</p>

<p><a href="https://github.com/joshuaswarren/omarchy-mlx/pull/3116">Omarchy MLX · Merged</a><br>After a restart, would the AI keep writing the same answer? I fixed how it saves its place. All 128 tests matched the uninterrupted run. In a CPU fixture with generated weights, the next nine tokens and their log probabilities matched the live cache after all 128 Q4 and Q8 restores.</p>

<p><a href="https://github.com/yaml/go-yaml/pull/551">go-yaml · Proposed</a><br>Changing how the reader held 40,000 records cut peak memory use from 722 to 350 MiB. The output stayed identical. The median of five alternating runs on a single line of JSON fell from 722 to 350 MiB. The output hashes matched.</p>

<p><a href="https://github.com/Alexays/Waybar/pull/5568">Waybar · Proposed</a><br>A hidden window changed its title 180 times. My patch skipped all 180 updates and kept every one when the window was in view. The median count across five paired runs fell to zero for the background window. All 180 foreground updates remained.</p>

<h2>Recent work</h2><ul>

<li><a href="https://github.com/joshuaswarren/omarchy-mlx/pull/3100">2026-12-29 · Merged · omarchy-mlx #3100</a><br>Kept the start of a conversation intact during replay.</li>

<li><a href="https://github.com/joshuaswarren/omarchy-mlx/pull/3098">2026-12-29 · Merged · omarchy-mlx #3098</a><br>Included the memory needed to read a prompt on Apple Silicon.</li>

<li><a href="https://github.com/omacom/omarchy/pull/25676">2026-12-29 · Opened · omarchy #25676</a><br>Told users when Wi-Fi timed out instead of blaming the password.</li>

<li><a href="https://github.com/ZaneRamseyGP/omarchy-control-center/commit/06de61c7d0567f6795579533c121b4508e47be07">2026-12-15 · Project · omarchy-control-center</a><br>Kept the microphone controls in sync with live changes.</li>

<li><a href="https://github.com/ZaneRamseyGP/omarchy-settings/commit/1a7af72b7fb58e49b412bcdaff29d650e469ce11">2026-12-14 · Project · omarchy-settings</a><br>Updated the Settings guide with timed captions and narration.</li>

</ul><h2>About me</h2><p>I’m a follower of Jesus and a husband. Through Greater Purpose Web, I build websites for churches, nonprofits and community organizations.</p>

<a href="https://x.com/ZaneRamseyGP">Find me on X</a> · <a href="https://greaterpurposeweb.com/">Greater Purpose Web</a> · <a href="https://github.com/ZaneRamseyGP/">GitHub</a>
