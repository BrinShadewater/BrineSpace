# BrineSpace

> “The station is quiet. That does not mean it is empty.”

You play BRINE, a damaged AI core rebuilding an underwater station on an alien
world. Draft room cards, rotate the blueprints and connect the modules. Somewhere
between the oxygen shortage and the next flood, you'll have to decide whether
you can afford to keep the lights on outside.

## Play BrineSpace

**[Download free on itch.io](https://brinshadewater.itch.io/brinespace)** ·
[Install and save guide](https://shadewaterlabs.com/projects/brinespace#brine-download-heading) ·
[Gameplay trailer from an earlier build](https://www.youtube.com/watch?v=Qotx5wmJt7M)

| Platform | Public build | Before you play |
| --- | --- | --- |
| Windows | **0.5.0** | Signed. Extract the whole ZIP. The offline game needs about 1.5 GB after extraction. |
| macOS | **0.4.0 RC1 preview** | Signed and notarized. Tested on Apple M4. Intel binaries are included, but physical Intel Macs remain untested. |
| iPad | In testing | No public download. |

Upgrading from Windows 0.4.0 RC1? Choose **Continue Loop** on the Recovery
Console to resume your checkpoint.

### What's new in [Windows 0.5.0](https://brinshadewater.itch.io/brinespace/devlog/1818677/brinespace-050-is-out-on-windows)

Vessari scouts have taken an interest in your drones. An encounter can turn into
a hull raid or a boarding. Powered exterior floodlights can drive them off, but
an infestation can outlast the raid. Inspect the room, contain it and set aside
resources for the cleanup.

The Recovery Console brings your current loop, the Codex, Meta Progression
and Room Layout Studio together. If you're reporting a bug, **Credits / Build**
shows the full build ID.

## How a loop works

Balance power, oxygen, food and materials. Send drones out to mine and salvage.
Find the missing crew and discover which rooms work better together. Keep a
pattern running for three consecutive cycles to stabilise it and double its
bonus in future loops.

Choose **Conclude Expedition** to bank Archived Data. Spend it on blueprints,
crew and companions for the next loop. BRINE has opinions. You have the budget.

BrineSpace is a Godot 4.7 roguelite still in development. Large stations can
slow down, particularly at higher simulation speeds.

## About this repository

**This is a code and documentation snapshot. A fresh clone cannot run or
export the game.** The playable builds are on [itch.io](https://brinshadewater.itch.io/brinespace).

The snapshot contains GDScript, scenes, configuration, text data, tools, tests
and development notes. The matching artwork, animation frames, audio, video,
fonts, binary resources and release packages stay outside the repository.
[See how the Desalination Unit was built](https://shadewaterlabs.com/projects/brinespace/asset-pipeline)
for an example of how the art fits the room geometry.

The original snapshot came from `main` at
`bcf9834a0ed62df3b1417b4a87ba68b035791c8f` on November 7, 2026.
Older Git history and LFS objects are intentionally absent. The snapshot
predates Windows 0.5.0. The release notes above describe the downloadable game.
Historical notes may refer to media and branches held only in the full project.

### Development reference

Read [AGENTS.md](AGENTS.md), the [snapshot status](docs/CURRENT_STATUS.md),
[development notes](docs/DEVELOPMENT_NOTES.md) and [NOTICE.md](NOTICE.md)
before changing the full local project. Development and gameplay tests require
a complete local copy with matching assets. GitHub CI runs
[`python tools/check_source_only.py`](tools/check_source_only.py) to check
tracked files for media and binary content. It does not build or test the game.
Keep generated media and player saves out of commits.

All rights reserved. See [NOTICE.md](NOTICE.md) for rights and reuse terms.
Third-party components retain their own licences.
