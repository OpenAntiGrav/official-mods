# OpenAntiGrav official mods

The project's own features that ship as mods: the game runs without any of them, and
each can be turned off on the MODS page like any other mod
([ADR-0083](https://github.com/topaxi/OpenAntiGrav/blob/main/docs/architecture/adr/0083-official-mods-are-a-public-folder-and-the-fingerprint-counts-race-changers.md)).
The engine repository mounts this one as a submodule at `assets/mods/official`, which is
on the game's default mod search path.

| Mod | What it adds |
| --- | --- |
| [`remix/`](remix/) (`oag.remix`) | RACE REMIX: a REMIX row under RACEBOX (and a tile on Wipeout 2048's grid) opening a page that races one title's track with another title's craft, from every disc this machine has. Its picks are saved under `[mod_settings."oag.remix"]`. Turned off, the row, the page and the tile are gone and nothing else changes. |
| [`hd-medals/`](hd-medals/) (`oag.hd-medals`) | HD Medals: Wipeout Pulse's Cell Selection draws each earned medal as Wipeout HD's own medal icon, in the difficulty block it was earned on. Needs a Wipeout HD disc image; without one the swatches stay. Off until turned on. |
| [`slipstream/`](slipstream/) (`oag.slipstream`) | Slipstream: a pickup from the weapon pads that carries the craft through a portal about two seconds further along the circuit (about a second untouchable, a little slower on exit). Needs room for the portal ahead; one portal at a time. Pulse, HD, Omega and 2048 (no Pure art). Off until turned on. |
| [`detonator-pulse/`](detonator-pulse/) (`oag.detonator-pulse`) | Pulse Detonator: Wipeout HD Fury's Detonator mode on Wipeout Pulse (PSP and PS2), with its own mine layouts, scoring, weapon table, HUD and a Detonator craft. Data only, as Pulse fallback entries (`fallback/wipeout-pulse/`); turned off, Pulse's MODE row has no DETONATOR. |
| [`pure-campaign/`](pure-campaign/) (`oag.pure-campaign`) | Pure Campaign: Wipeout Pure's campaign on Wipeout Pulse PSP, with Pulse craft on Pure's circuits. Needs a Wipeout Pure disc image. **Local branch only**: its medal targets are derived from Pure's. |
| [`rocket-fx/`](rocket-fx/) (`oag.rocket-fx`) | Smoke Trail Rockets: a rocket effect of our own for Wipeout Pulse (PSP and PS2) and Wipeout Pure, in place of the flare and blasts their discs author. Data only: three effect files taking over the disc's triggers through `[effects]` `as`, and four puff sprites. Changes only the picture. Off until turned on. |
| [`trail-hits/`](trail-hits/) (`oag.trail-hits`) | Trail Hit Sparks: sparks off a craft flying in a rival's engine trail, sparks of our own on Wipeout Pulse and Pure, in the hue of the trail hit. Data only: one effect file taking over the `trail-hitship` trigger and one sprite. Changes only the picture. Off until turned on. |
| [`rebalance/`](rebalance/) (`oag.rebalance`) | Rebalance: Wipeout Pulse's Eliminator, campaign events included, with a weaker, shorter leech beam that is easier to break (a full beam takes about 70 energy, not 325) and a 2.5 s Shield. Four values of the disc's weapon table, set by name. On by default. |

The format is documented in the engine repository: `docs/tools/mods.md`.

## Rules

- **No game content.** Nothing extracted from a disc. The one exception is a mod's own README screenshots (frames of the game running, never assets), as in `remix/`.
- One folder per mod, each with its own `oag-mod.toml`.
- A mod here names only engine vocabulary (rows, pages, queries, `launch_race`, effect
  triggers, fallback entries by their asset path); the
  engine names no mod of this repository.

## Licence

Dual-licensed under [MIT](LICENSE-MIT) or [Apache 2.0](LICENSE-APACHE), at your option.
