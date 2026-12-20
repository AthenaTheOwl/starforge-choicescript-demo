# starforge-choicescript-demo

The medical bay has six cots and four are taken. Worker 394 gets forty-eight hours
off-shift, unpaid, interest accruing at standard rates, and a waiver to sign. That
scene is one of 67 here, with a stat sheet drawn up beside them that no choice
writes on yet.

## What it does

[Starforge Canticles](https://www.royalroad.com/fiction/149065/starforge-canticles)
is a serialized speculative-fiction novel by Cessnya Lin. This repo takes the full
released Act 1 route and turns it into a playable ChoiceScript game: every main
chapter, the optional lettered scenes hanging off them, and five declared stats —
resolve, empathy, tech, lattice, crew_trust, all starting at a neutral 50 — plus a
counter for scenes seen. The stats show on the stats screen, but no choice reads or
changes them yet; the scene counter is the only number that moves.

ChoiceScript is the stat-sheet branch of the family. The Twine, Ren'Py, and Godot
builds tell the same Act 1 a different way; this one is the version built around a
stat sheet, and a test harness that plays the game ten thousand times to make sure
none of those choices walks you into a wall.

## Try it

[Download the offline game](https://github.com/AthenaTheOwl/starforge-choicescript-demo/raw/refs/heads/main/docs/starforge-act-1.zip). Extract the ZIP and open **Play Starforge.html**. Choose **Begin Act 1** and press **Next**. **Show Stats** displays the five starting attributes and your scene count. Keep the tab open as you read. Refreshing this edition starts the route over.

To rebuild the reader archive from the checked-in game, run `python tools/package_reader.py` with Node installed.

## Verify the route

One command. It runs the release gate — a public-scope check, a path-and-dead-letter audit,
then ChoiceScript's own quicktest and randomtest against the vendored engine:

```powershell
python tools\check_release.py
```

Abridged output (the `+` lines print your full interpreter path, and the timing
varies by machine):

```
== Public-scope validation ==
+ python tools/validate_public_scope.py
public-scope validation passed

== Playtest path/dead-letter audit ==
+ python tools/playtest_audit.py
ChoiceScript playtest audit
- scene_list entries: 67
- scene files: 68
- choices: 143
- stat mutations: 65
- scene refs: 143
- dead-letter marker hits: 0
playtest audit passed

== ChoiceScript quicktest ==
+ node quicktest.js starforge_test
QUICKTEST PASSED

== ChoiceScript randomtest ==
+ node randomtest.js game=starforge_test num=10000 seed=0 showCoverage=false showChoices=false
RANDOMTEST PASSED
Time: <n>s

release gate passed
```

143 choice options across 66 choice points, 65 `*set` lines, zero dead letters
(the audit reports dead-letter markers but does not fail the gate on them). The
audit calls those `*set` lines "stat mutations", but all 65 are
`*set scenes_seen +1`, the scene counter ticking over;
none touches the five stats, and no `*if` reads them. randomtest sends 10,000 blind
playthroughs through the whole branch tree on a fixed seed; if any of them hit a
scene that doesn't exist or a `*goto` with nowhere to land, the gate fails and so
does the build. Green means the route holds.

For a clean strict local proof run, use
`python tools\check_release.py --clean --fail-on-generated`. In the local
five-repo cluster, use
`python tools\check_release.py --clean --fail-on-generated --regenerate` to
regenerate from `../starforge-narrative-tools/prose/act1` before validation.

## Live demo

The `web/` directory is a self-contained static ChoiceScript build — the vendored
runtime plus the generated Act 1 game. No build step, no server-side code, so it
deploys to Vercel as a static site.

- Deploy target: Vercel (static, no build). Config: [`vercel.json`](vercel.json)
  sets `outputDirectory: "web"` with no build command.
- Entry point: `web/index.html`, which redirects to `web/mygame/index.html`.

Deploy from this repo root with the Vercel CLI:

```bash
vercel deploy --prod
```

Or import the repo in the Vercel dashboard; the included `vercel.json` serves
`web/` directly with no framework preset.

<!-- live-url: (add the vercel url here once deployed) -->

## Run locally

```powershell
python -m http.server 8001 --directory web
```

Open `http://localhost:8001/mygame/index.html`.

## How it connects

Same Act 1, four playable shapes. This repo is the stat-sheet one; the rest of the
Starforge cluster does it differently:

- [starforge-narrative-tools](https://github.com/AthenaTheOwl/starforge-narrative-tools) — the public Act 1 corpus plus the conversion and validation tooling everything else feeds from.
- [starforge-twine-demo](https://github.com/AthenaTheOwl/starforge-twine-demo) — the full Act 1 route as a single-HTML Twine/SugarCube build.
- [starforge-renpy-demo](https://github.com/AthenaTheOwl/starforge-renpy-demo) — the Act 1 Ren'Py visual-novel copy.
- [starforge-rpg-prototype](https://github.com/AthenaTheOwl/starforge-rpg-prototype) — the Act 1 Godot RPG prototype copy.

## Layout

What's in the repo, and what's deliberately kept out:

- `web/mygame/` — the playable ChoiceScript source (67 scenes plus stats screen).
- `tools/generate_full_act1.py` — the source-to-scene generator.
- `tools/vendor/choicescript/` — the engine and test-harness snapshot.
- `tools/check_release.py` — the deterministic gate; `tools/playtest_audit.py` the path audit.
- repo-brain and spec docs under `docs/`.

Left out on purpose: unreleased later-act prose and spec content, runtime logs and
generated test output, and the Ren'Py / Godot / Twine build artifacts that live in
their own repos.

[Current verification scope](docs/verification-scope.md) records the October 18,
2026 quicktest and 10,000-iteration seeded randomtest, with their coverage limits.

## License

The repository includes a [project MIT license](LICENSE). The bundled ChoiceScript interpreter carries its own [ChoiceScript License v1.0](tools/vendor/choicescript/LICENSE.txt). The four OpenDyslexic fonts carry Abbie Gonzalez’s copyright notice and the [SIL Open Font License 1.1](web/OpenDyslexic-LICENSE.txt). The downloadable reader includes all three notices.
