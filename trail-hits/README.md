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

## Files

- `fx/OAGTrailHit.toml`: the effect.
- `fx/OAGTrailSpark.oagmask`: our sprite, drawn by `src/gen_sparks.py`.
