# Rebalance (`oag.rebalance`)

Tunes Wipeout Pulse's Eliminator. On by default; turn it off on the MODS page to race the disc's own numbers.

**Why.** The original's Eliminator leech beam is a long-standing player complaint: on the disc's
numbers it empties a full shield in under 3 seconds while the drained craft is on half thrust,
and held for its 10 seconds it takes about 325 energy. With this mod it stays a threat (about 70
energy for a full beam) without killing in one beam, the tether is slightly easier to break, and
the Shield lasts as long as in Wipeout HD's Eliminator.

| Eliminator value | Disc | With the mod |
| --- | --- | --- |
| LeachBeam `damage` (energy a tick) | 0.5 | 0.2 |
| LeachBeam `active_time` (seconds) | 10 | 5 |
| LeachBeam `slowShipFactor` (the drained craft's thrust) | 0.5 | 0.6 |
| Shield `time` (seconds) | 1 | 2.5 |

Every other value is the one your disc authors, and the ordinary race modes are untouched. It
applies to every Pulse Eliminator race, **campaign events included**, on a PSP and a PS2 disc;
the campaign's medal targets are unchanged. It changes a race's rules: a LAN or player-hosted
race mounts the host's mods, so a joiner needs it installed (on or off; its own switch is left as
it was).

The whole mod is `oag-mod.toml`: a `[weapon-stats]` table (`docs/tools/mods.md` in the engine
repository, "Weapon tuning"). It ships no game content.
