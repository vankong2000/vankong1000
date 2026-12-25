"""Validated, non-destructive character variant customization for OXYGEN Forge."""
from copy import deepcopy

AGE_PROFILES = {
    "child": {"height": 1.18, "head": 1.22, "body": 0.82},
    "teen": {"height": 1.58, "head": 1.08, "body": 0.94},
    "adult": {"height": 1.80, "head": 1.00, "body": 1.00},
    "elderly": {"height": 1.70, "head": 1.03, "body": 0.98},
}
PRESENTATIONS = {"neutral", "feminine", "masculine"}
HAIR_STYLES = {"spiky", "swept", "curly", "long", "cap", "bun", "short",
               "headphones", "wavy", "braided"}
OUTFITS = {"hoodie", "jacket", "shirt", "uniform", "coat", "sports_kit"}
COLOR_KEYS = {"skin", "hair", "clothes"}


def customize_character(base, *, name=None, age_group=None, presentation=None,
                         hair=None, outfit=None, colors=None, proportions=None,
                         character_role=None):
    """Return an independent build_character spec with validated overrides.

    The source preset is never mutated. Age profiles provide sensible starting
    proportions; explicit proportion overrides take precedence.
    """
    if not isinstance(base, dict) or not base.get("id"):
        raise ValueError("base character spec must be a dictionary with an id")
    result = deepcopy(base)
    if age_group is not None:
        if age_group not in AGE_PROFILES:
            raise ValueError(f"age_group must be one of {sorted(AGE_PROFILES)}")
        profile = AGE_PROFILES[age_group]
        result.setdefault("proportions", {}).update({
            "height": profile["height"], "head": profile["head"], "body": profile["body"]
        })
        result["age_group"] = age_group
        if age_group == "elderly" and not (colors or {}).get("hair"):
            result.setdefault("colors", {})["hair"] = "#AEB7C2"
    if presentation is not None:
        if presentation not in PRESENTATIONS:
            raise ValueError(f"presentation must be one of {sorted(PRESENTATIONS)}")
        result["presentation"] = presentation
    if hair is not None:
        if hair not in HAIR_STYLES:
            raise ValueError(f"hair must be one of {sorted(HAIR_STYLES)}")
        result["hair"] = hair
    if outfit is not None:
        if outfit not in OUTFITS:
            raise ValueError(f"outfit must be one of {sorted(OUTFITS)}")
        result["outfit"] = outfit
    if colors:
        unknown = set(colors) - COLOR_KEYS
        if unknown:
            raise ValueError(f"unsupported color keys: {sorted(unknown)}")
        for key, value in colors.items():
            if not isinstance(value, str) or len(value) != 7 or not value.startswith("#"):
                raise ValueError(f"{key} must be a #RRGGBB hex color")
            try: int(value[1:], 16)
            except ValueError as exc: raise ValueError(f"{key} must be a #RRGGBB hex color") from exc
            result.setdefault("colors", {})[key] = value.upper()
    if proportions:
        allowed = {"height", "head", "body"}
        unknown = set(proportions) - allowed
        if unknown: raise ValueError(f"unsupported proportion keys: {sorted(unknown)}")
        for key, value in proportions.items():
            value = float(value)
            if value <= 0 or value > 3:
                raise ValueError(f"{key} must be greater than 0 and at most 3")
            result.setdefault("proportions", {})[key] = value
    if name: result["name"] = str(name)
    if character_role: result["character_role"] = str(character_role)
    result["variant_of"] = base["id"]
    return result
