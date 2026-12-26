import copy
import pytest
from oxygen_forge.characters.rig25d import (
    clone_25d_variant, oxygen_hero_25d_spec, validate_25d_spec,
)


def test_hero_contract_is_2_5d_in_a_real_3d_world():
    spec = oxygen_hero_25d_spec()
    assert validate_25d_spec(spec)
    assert spec["projection"] == "2.5d_layered_puppet"
    assert spec["environment"]["renderer"] == "3d"
    assert len(spec["expressions"]) == 18
    assert spec["hands"]["finger_count"] == 5


def test_variant_is_non_destructive():
    base = oxygen_hero_25d_spec()
    original = copy.deepcopy(base)
    variant = clone_25d_variant(base, name="Azure Scout",
        palette={"hair": "#22AAFF"}, hair="short swept cyan undercut",
        wardrobe="navy varsity jacket")
    assert variant["variant_of"] == "oxygen_hero"
    assert variant["palette"]["hair"] == "#22AAFF"
    assert base == original


def test_missing_wrist_pivot_is_rejected():
    spec = oxygen_hero_25d_spec()
    del spec["pivots"]["wrist.L"]
    with pytest.raises(ValueError, match="missing articulation pivots"):
        validate_25d_spec(spec)


def test_duplicate_depth_is_rejected():
    spec = oxygen_hero_25d_spec()
    spec["layers"][1]["depth"] = spec["layers"][0]["depth"]
    with pytest.raises(ValueError, match="unique"):
        validate_25d_spec(spec)


def test_full_3d_projection_is_rejected():
    spec = oxygen_hero_25d_spec()
    spec["projection"] = "full_3d_humanoid"
    with pytest.raises(ValueError, match="projection"):
        validate_25d_spec(spec)
