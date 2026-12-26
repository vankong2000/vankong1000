"""Validated layered 2.5D character puppet contract for OXYGEN Forge."""
from copy import deepcopy

REQUIRED_LAYERS = ("back_hair", "torso", "hood", "rear_arm", "rear_hand",
                   "legs", "neck", "head", "face", "front_hair",
                   "front_arm", "front_hand")
REQUIRED_PIVOTS = ("root", "hip", "chest", "neck", "head", "shoulder.L",
                   "elbow.L", "wrist.L", "shoulder.R", "elbow.R", "wrist.R",
                   "hip.L", "knee.L", "ankle.L", "hip.R", "knee.R", "ankle.R")
EXPRESSIONS = ("neutral", "confident", "happy", "sad", "angry", "surprised",
               "curious", "worried", "thinking", "disgusted", "laughing",
               "scared", "determined", "sleepy", "confused", "wink",
               "talking", "shouting")


def oxygen_hero_25d_spec():
    """Canonical OXYGEN identity as a layered puppet, not a full-3D human."""
    return {
        "schema_version": 1, "id": "oxygen_hero", "name": "OXYGEN Hero",
        "projection": "2.5d_layered_puppet",
        "identity": {
            "head": "large pale cyan gradient round head",
            "hair": "voluminous layered electric-blue and cyan swept spikes",
            "eyes": "half-lidded deep blue eyes",
            "brows": "thick dark expressive brows",
            "expression": "confident mischievous smirk",
            "wardrobe": "black oversized hoodie with purple trim and cyan drawstrings"
        },
        "palette": {"skin": "#BDEFFF", "skin_shadow": "#35BDEB",
                    "hair": "#087DFF", "hair_highlight": "#20E9FF",
                    "clothes": "#171521", "accent": "#C52BFF",
                    "drawstrings": "#00DFFF", "line": "#080B22"},
        "layers": [{"id": name, "depth": i * 0.012,
                    "parallax": 0.0 if name in {"face", "front_hair", "front_hand"} else 0.15}
                   for i, name in enumerate(REQUIRED_LAYERS)],
        "pivots": {name: {"x": 0.0, "y": 0.0, "rotation": 0.0}
                   for name in REQUIRED_PIVOTS},
        "hands": {"finger_count": 5, "opposable_thumb": True,
                  "articulated": ["wrist", "thumb", "index", "middle", "ring", "little"]},
        "expressions": list(EXPRESSIONS),
        "motion_profiles": ["idle", "walk", "run", "wave", "point", "think", "reach"],
        "environment": {"renderer": "3d", "receives_shadows": True,
                        "casts_contact_shadow": True, "grounded_scale": True}
    }


def validate_25d_spec(spec):
    """Raise ValueError when a layered 2.5D puppet contract is incomplete."""
    if not isinstance(spec, dict) or spec.get("projection") != "2.5d_layered_puppet":
        raise ValueError("projection must be 2.5d_layered_puppet")
    layers = spec.get("layers")
    if not isinstance(layers, list):
        raise ValueError("layers must be a list")
    ids = [item.get("id") for item in layers if isinstance(item, dict)]
    missing = sorted(set(REQUIRED_LAYERS) - set(ids))
    if missing:
        raise ValueError("missing character layers: " + ", ".join(missing))
    depths = [float(item["depth"]) for item in layers]
    if len(depths) != len(set(depths)):
        raise ValueError("layer depths must be unique to avoid z-fighting")
    if depths != sorted(depths):
        raise ValueError("layers must be ordered back-to-front by depth")
    pivots = spec.get("pivots", {})
    missing_pivots = sorted(set(REQUIRED_PIVOTS) - set(pivots))
    if missing_pivots:
        raise ValueError("missing articulation pivots: " + ", ".join(missing_pivots))
    hands = spec.get("hands", {})
    if hands.get("finger_count") != 5 or not hands.get("opposable_thumb"):
        raise ValueError("each hand requires five digits and an opposable thumb")
    if not set(EXPRESSIONS).issubset(set(spec.get("expressions", []))):
        raise ValueError("all 18 standard facial expressions are required")
    if spec.get("environment", {}).get("renderer") != "3d":
        raise ValueError("2.5D characters must be composited into a real 3D environment")
    return True


def clone_25d_variant(base, *, name=None, palette=None, hair=None, wardrobe=None):
    """Clone visual identity safely; the source specification is never mutated."""
    validate_25d_spec(base)
    variant = deepcopy(base)
    if name:
        variant["name"] = str(name)
    if palette:
        unknown = set(palette) - set(base["palette"])
        if unknown:
            raise ValueError("unsupported palette keys: " + ", ".join(sorted(unknown)))
        for key, value in palette.items():
            if not isinstance(value, str) or len(value) != 7 or not value.startswith("#"):
                raise ValueError(f"{key} must be a #RRGGBB color")
            int(value[1:], 16)
            variant["palette"][key] = value.upper()
    if hair:
        variant["identity"]["hair"] = str(hair)
    if wardrobe:
        variant["identity"]["wardrobe"] = str(wardrobe)
    variant["variant_of"] = base["id"]
    return variant
