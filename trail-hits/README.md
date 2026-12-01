# Trail Hit Sparks (`oag.trail-hits`)

A craft flying in a rival's engine trail throws sparks off its hull. Wipeout
HD does this in the original; Wipeout 2048 and the Omega Collection ship such an effect and
never fire it; Wipeout Pulse and Pure have none. This mod is a close match of HD's look drawn
from our own files, so it needs no other disc.

Turned on, it plays on every title, in place of HD's own burst on HD. It is cosmetic: only the
picture changes, so it carries no `fallback/` entries and stays out of the LAN and online
fingerprint. Off until you turn it on on the MODS page; it applies from the next race.

## Files

- `fx/OAGTrailHit.toml`, `fx/OAGTrailHitViolet.toml`, `fx/OAGTrailHitRed.toml`: the effect in
  blue (HD, 2048, Omega), violet (Pulse, Pure) and red, written by `src/gen_effects.py`.
- `fx/OAGTrailSpark.oagmask`: our sprite, drawn by `src/gen_sparks.py`.
