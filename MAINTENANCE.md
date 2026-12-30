# Zane Ramsey’s illustrated profile

The README is one continuous SVG selected by screen size and color preference. It links to the interactive version in docs/index.html. The standalone HTML file contains the artwork, controls, a keyboard-accessible text view and the public links. It runs offline. GitHub displays animation in the README, but the demos require the HTML page. TEXT.md is a separate searchable copy.

## Files to edit

- scripts/build.py draws the monogram, wallpaper, frosted glass, desktop models, copy, publication links and result diagrams. Edit the text constants or the PROJECTS and PATCHES data here.
- content/reader.html holds the interactive behavior, controls and the seven questions. The template comments mark where the generated art and text belong.
- scripts/workbench.py supplies public activity. Update the allowlists here. SHORT in the drawing script provides plain-language descriptions for specific verified changes. New activity otherwise uses the first line of the public GitHub subject.
- activity.json is the last generated public selection. The script writes the graphics into assets/studio. The rest of assets and docs includes older work that this edition does not load.

## Local checks

Run the following commands from the repository root with Python 3.11 or later.

```sh
python3 -B scripts/build.py
python3 -B -m unittest discover -s scripts
git diff --check
```

Open docs/index.html. Try the theme, interrupt the panel, restore a missing reading, switch questions and change the number of attempts. Check both color preferences and use a small viewport. The controls model interactions for demonstration. The 25-cent cost is an example. The open-source measurements are linked to their source reports.

To refresh the data, run `python3 -B scripts/workbench.py`. It uses anonymous public requests, never local credentials. It samples recent public work in the allowlisted repositories and includes a release when available. It stops on failed requests. No browser analytics, external fonts or secret keys are required.

## Publication

This edition replaces the previous Pages home page when deployed. The configured repository publishes main /docs. Keep SITE in scripts/build.py aligned with the published URL.

The optional workflow runs daily at 10:27 UTC or by manual dispatch on main. It stages only the generated files and needs contents write. Repository branch protections still apply. GitHub does not normally trigger a branch-based Pages build from a commit made with GITHUB_TOKEN. The profile artwork reflects those changes directly. The hosted interactive snapshot catches up on the next ordinary Pages deployment. The workflow has not been run remotely as part of the local preview.
