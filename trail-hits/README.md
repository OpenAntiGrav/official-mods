# Trail Hit Sparks (`oag.trail-hits`)

A craft flying in a rival's engine trail throws sparks off its hull. Wipeout HD does this in
the original; Wipeout Pulse and Pure have no such effect. This mod plays sparks of our own on
Pulse (PSP and PS2) and Pure, drawn from our own files, so it needs no other disc. The sparks take
the hue of the trail that was hit (violet on the PSP, pink-magenta on the PS2). HD, 2048 and the
Omega Collection are not among its titles and keep their own.

![Violet sparks off a craft flying in a rival's engine trail, Wipeout Pulse on the PSP disc](trail-hits-pulse.png)

It is cosmetic: only the picture changes, so it carries no `fallback/` entries and stays out of
the LAN and online fingerprint. Off until you turn it on on the MODS page; it applies from the
next race.

## About the screenshot

The image is a frame of this engine running its owner's own copy of the game, shown as
illustration, with the craft posed inside a rival's trail. It is credited to its rights holders:
Wipeout and related names belong to their owners, and the project is not affiliated with or
endorsed by Sony Interactive Entertainment or Studio Liverpool. It can be removed on request (see
the engine repository's `docs/overview/legal.md`). The mod itself contains no game content.

To remake it, render Pulse PSP EU headless from the engine checkout with only this mod enabled
(`OAG_MODS` pointing at a directory holding a `trail-hits` symlink, and a fresh profile whose
`settings.toml` has `[mods] enabled = ["oag.trail-hits"]`):

```sh
oag-game data/images/pulse-psp-eu.chd --race --team ASSEGAI --mode single_race --no-audio \
  --size 1280x720 --ticks 0 \
  --camera-pose=-81.139919,-44.076066,-170.663958,0.897876,-0.319034,-0.303375,0.001162,0.999834,-0.018205 \
  --camera-fov 60 --field-from trail-hits/src/shot-field.csv --field-warmup --pose-hold --pose-hold-ticks \
  --screenshot trail-hits-pulse.png
optipng -quiet -o5 -strip all trail-hits-pulse.png
```

## Files

- `fx/OAGTrailHit.toml`: the effect.
- `fx/OAGTrailSpark.oagmask`: our sprite, drawn by `src/gen_sparks.py`.
- `src/shot-field.csv`: the two placed craft the screenshot is rendered from.
