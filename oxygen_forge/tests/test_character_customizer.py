import pytest
from oxygen_forge.characters.customizer import customize_character

BASE = {
    "id": "oxygen_milo_02", "name": "Milo", "hair": "swept", "outfit": "jacket",
    "proportions": {"height": 1.72, "head": 1.02, "body": .94},
    "colors": {"skin": "#32C7D9", "hair": "#124E75", "clothes": "#202A36"}
}


def test_child_variant_changes_proportions_without_mutating_base():
    child = customize_character(BASE, age_group="child", hair="curly")
    assert child["proportions"]["height"] == 1.18
    assert child["proportions"]["head"] > BASE["proportions"]["head"]
    assert child["hair"] == "curly"
    assert BASE["hair"] == "swept"
    assert "age_group" not in BASE


def test_elderly_variant_gets_gray_hair_but_accepts_custom_color():
    elderly = customize_character(BASE, age_group="elderly")
    assert elderly["colors"]["hair"] == "#AEB7C2"
    custom = customize_character(BASE, age_group="elderly", colors={"hair": "#554433"})
    assert custom["colors"]["hair"] == "#554433"


def test_presentation_outfit_and_proportions_are_editable():
    variant = customize_character(BASE, presentation="feminine", outfit="coat",
                                  proportions={"height": 1.65}, character_role="teacher")
    assert variant["presentation"] == "feminine"
    assert variant["outfit"] == "coat"
    assert variant["proportions"]["height"] == 1.65
    assert variant["character_role"] == "teacher"


@pytest.mark.parametrize("kwargs", [
    {"age_group": "infant"},
    {"hair": "invalid"},
    {"outfit": "armor"},
    {"colors": {"skin": "blue"}},
    {"proportions": {"height": 0}},
])
def test_invalid_variant_options_are_rejected(kwargs):
    with pytest.raises(ValueError):
        customize_character(BASE, **kwargs)
