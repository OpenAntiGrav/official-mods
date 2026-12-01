#!/usr/bin/env python3
"""Writes the three effect files, which differ only in colour: blue, violet and red.

    python3 trail-hits/src/gen_effects.py
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "fx"

COLOURS = {
    "OAGTrailHit": {
        "sparks": [(0.0, "#e0e8ff"), (0.15, "#6c80ff"), (0.6, "#4a58ff"), (1.0, "#5428d0")],
        "which": "blue",
    },
    "OAGTrailHitViolet": {
        "sparks": [(0.0, "#f0e0ff"), (0.15, "#a060ff"), (0.6, "#8038f0"), (1.0, "#5810b0")],
        "which": "violet",
    },
    "OAGTrailHitRed": {
        "sparks": [(0.0, "#ffffff"), (0.17, "#ffb0a0"), (0.6, "#ff6a54"), (1.0, "#c81c10")],
        "which": "red",
    },
}

TEMPLATE = '''# The Trail Hit Sparks mod's burst in {which}: what a craft flying in a rival's engine trail
# throws off its hull. Units: ticks (60 a second), world units per tick, degrees. Written by
# src/gen_effects.py; the sprite is src/gen_sparks.py's.

toml-schema = {{ location = "https://oag.topaxi.com/mods/schemas/v1/effect.tosd", version = "1.0.0" }}

# Sparks thrown every way off the hull. They keep half the craft's speed, so they
# stream back from it, and each is drawn as a short streak from where it was to where it is.
[[emitter]]
name = "sparks"
duration = 1
per-emission = [24, 30]
lifetime = [17, 7]
speed = [0.22, 0.17]
spread = 180
drag = 0.9
inherit-velocity = 0.5
streak = 0.6
live-cap = 128
size = [[0.0, 0.13], [0.18, 0.17], [1.0, 0.09]]
alpha = [[0.0, 1.0], [0.55, 0.85], [1.0, 0.0]]
colour = {sparks}
texture = "fx/OAGTrailSpark.oagmask"
'''

for name, c in COLOURS.items():
    stops = lambda s: "[" + ", ".join('[%s, "%s"]' % (a, h) for a, h in s) + "]"
    (OUT / f"{name}.toml").write_text(
        TEMPLATE.format(which=c["which"], sparks=stops(c["sparks"])))
