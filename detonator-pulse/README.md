# Pulse Detonator (`oag.detonator-pulse`)

Detonator on Wipeout Pulse. Wipeout Pulse ships no such mode; Wipeout HD Fury introduced it.
This mod brings it to Pulse on the PSP and the PS2: clear a Zone circuit of mines and bombs
with a pulse cannon and an EMP, on a Detonator craft of its own. It uses your own Wipeout
Pulse disc image for the circuits, mines and effects: it adds no game content of its own.

![A Pulse Detonator race: the Detonator craft on a Zone circuit with mines ahead, the EMP gauge bottom left and the clip bottom right.](detonator-race.png)

## What you get

- **DETONATOR** in the MODE row of Pulse's RACEBOX. The CIRCUIT row then lists the Zone
  circuits.
- Detonator's rules as Wipeout HD Fury has them: mines and bombs laid stage by stage, a pulse
  cannon with 15 volleys, and an EMP charged by driving over the red pads.
- A HUD laid out the way Fury's is: the score and the EMP gauge bottom left, the clip bottom right.
- A Detonator craft of its own, painted in each team's Zone colours, on Ship Select and in the
  race. The PS2 has a model of its own.

Turn the mod off on the MODS page and Pulse has no Detonator: the MODE row loses it and
nothing of it is loaded. Detonator is single player, so a LAN or online race never loads
the mod's files, and having it on or off does not stop you racing other players.

## How to use it

1. Open **RACEBOX** on Wipeout Pulse.
2. Set **MODE** to **DETONATOR**.
3. Pick a circuit, then your team, and start.

From the command line: `oag-game <pulse disc> --race --mode detonator`.

## About the screenshot

The image is a frame of this engine running its owner's own copy of the game, shown as
illustration. It is credited to its rights holders: Wipeout and related names belong to
their owners, and the project is not affiliated with or endorsed by Sony Interactive
Entertainment or Studio Liverpool. It can be removed on request (see the engine
repository's `docs/overview/legal.md`). The mod itself contains no game content.

## Files

- `oag-mod.toml`: the mod manifest.
- `fallback/wipeout-pulse/`: Pulse asset entries this mod adds, named by their path. The disc
  has none of these names, so nothing of the disc is replaced:
  - `Data/XML/DetonatorLayouts_Pulse/`: the mine layouts and stage counts
    (`PatternFile.xml`, `GamePlayValues.xml`), the scoring (`DetonatorScoring.xml`), the
    weapon table (`WeaponStats_Detonator.xml`) and the HUD layouts (`Detonator_HUD.xml`, and
    `Detonator_HUD_PS2.xml` in the PS2's 640x448 grid);
  - `Data/Ships/Detonator_Pulse/`: the two craft hulls (`hull.glb` on the PSP's Zone hull,
    `hull_ps2.glb` on the PS2's), edited in Blender with the engine's `scripts/blender/oag_hull.py`.

The formats and the mode are documented in the engine repository: `docs/tools/mods.md`
("Fallback entries"), `docs/gameplay/detonator-pulse.md` and `docs/formats/own-hull.md`.
