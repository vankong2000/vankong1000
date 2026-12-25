"""Reusable camera framing presets in Blender-friendly units."""
PRESETS = {
 "wide": {"lens_mm": 24, "distance": 9.0, "height": 2.2, "target_height": 1.2},
 "medium": {"lens_mm": 50, "distance": 5.0, "height": 1.8, "target_height": 1.25},
 "closeup": {"lens_mm": 85, "distance": 2.8, "height": 1.65, "target_height": 1.45},
 "over_shoulder": {"lens_mm": 50, "distance": 3.5, "height": 1.7, "target_height": 1.3},
 "top_down": {"lens_mm": 35, "distance": 7.0, "height": 8.0, "target_height": 0.0},
}
def get_preset(name: str) -> dict:
    try: return dict(PRESETS[name])
    except KeyError: raise ValueError(f"unknown camera preset: {name}") from None
