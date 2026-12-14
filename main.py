"""Warm lifestyle-studio formula with a scale-prop slot for small goods."""

import os

TEXT = (
    "FORMULA: [STYLE: warm lifestyle-studio] photo of [PRODUCT] on "
    "[SURFACE/BACKGROUND: pale oak + cream seamless wall], "
    "[ANGLE: 45-degree three-quarter], [LENS: 50mm, f/5.6], "
    "[LIGHTING: diffused window light left, reflector right, soft shadows], "
    "one scale prop: [PROP], label facing camera, true colour, no "
    "people/text/watermark, 4:5 crop.\n"
    "EXAMPLE: Warm lifestyle-studio photo of an amber scented candle on pale "
    "oak against a cream wall, 45-degree view, 50mm f/5.6, diffused window "
    "light left, reflector right, matchbox beside for scale, label to camera, 4:5."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
