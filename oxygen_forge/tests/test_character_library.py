import json
from pathlib import Path

LIBRARY = Path(__file__).parents[1] / "assets" / "characters" / "library.json"

def test_character_library_has_unique_complete_presets():
    data=json.loads(LIBRARY.read_text(encoding="utf-8"))
    characters=data["characters"]
    ids=[item["id"] for item in characters]
    assert len(characters) >= 70
    assert len(ids) == len(set(ids))
    assert "oxygen_hero" in ids
    assert all(item.get("hair") and item.get("outfit") and item.get("colors") for item in characters)
    assert len({item["hair"] for item in characters}) >= 6
    assert len({item["outfit"] for item in characters}) >= 5
