# Smoke Trail Rockets (`oag.rocket-fx`)

A rocket effect of its own for Wipeout Pulse (PSP and PS2) and Wipeout Pure, in place of the
flare and blasts their discs author: a rocket with a lit tail, a pale smoke trail that
outlives it, a flash at the muzzle, and a fireball with sparks and smoke where it lands.
Opponents' rockets draw it too. It is cosmetic: only the picture changes.

![A volley of three rockets leaving a Pulse craft on Talon's Junction, each with a lit tail and a pale smoke trail behind it.](volley-pulse.png)

![A second later: the smoke trail still hangs along the wall, and a fireball with smoke rises where a rocket landed up ahead.](smoke-and-impact-pulse.png)

It carries no `fallback/` entries (the puff sprites are ordinary files in `fx/`), so it stays
out of the LAN and online fingerprint and a replay never requires it: players with it on and
off race each other, and each sees their own choice.

Off until you turn it on on the MODS page; it applies from the next race.

Wipeout HD's rocket is the reference for which elements exist; the look is Pulse's. Nothing
is read or copied from any disc. The engine's page on it is
`docs/rendering/own-rockets.md`.

## Files

- `fx/OAGRocketFlight.toml`, `fx/OAGRocketImpactTrack.toml`, `fx/OAGRocketImpactCraft.toml`:
  the effects, on the `rocket-flare`, `track-blast` and `craft-blast` triggers.
- `fx/OAGRocketPuff1..4.oagmask`: 64 x 64 puff sprites, drawn by `src/gen_puffs.py`.
