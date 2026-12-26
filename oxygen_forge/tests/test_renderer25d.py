from pathlib import Path
import xml.etree.ElementTree as ET
from oxygen_forge.characters.renderer25d import render_hero_svg


def test_renderer_emits_valid_layered_svg(tmp_path):
    out = tmp_path / "hero.svg"
    result = render_hero_svg(out)
    assert result["ok"] and result["projection"] == "2.5d_layered_puppet"
    root = ET.parse(out).getroot()
    ids = {node.attrib.get("id") for node in root.iter()}
    for layer in ("back_hair", "torso", "legs", "neck", "head", "face",
                  "front_hair", "front_arm", "front_hand"):
        assert layer in ids


def test_renderer_uses_variant_palette(tmp_path):
    from oxygen_forge.characters.rig25d import clone_25d_variant, oxygen_hero_25d_spec
    spec = clone_25d_variant(oxygen_hero_25d_spec(),
                             palette={"hair": "#11AAEE"})
    out = tmp_path / "variant.svg"
    render_hero_svg(out, spec)
    assert "#11AAEE" in out.read_text()
