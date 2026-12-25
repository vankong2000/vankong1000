from oxygen_forge.core.project import create_project,validate_project
from oxygen_forge.characters.generator import generate_character
from oxygen_forge.animation.timeline import seconds_to_frames,validate_clip
def test_project(tmp_path): assert validate_project(create_project('Film',tmp_path))['ok']
def test_character_seed(): assert generate_character(12)==generate_character(12)
def test_timing(): assert seconds_to_frames(2.5,60)==150
def test_clip(): assert validate_clip({'start_frame':1,'end_frame':9,'action':'walk'})==[]