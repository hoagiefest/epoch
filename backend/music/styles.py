"""Styles: presets for each subgenre"""
from music.models import Style

DEFAULT_STYLE = "hard_techno"

STYLES = {
    "hard_techno": Style(
        name="Hard techno",
        modes=("Locrian", "Phrygian", "Aeolian", "Dorian"),
        tempo_slowest=138.0, tempo_fastest=152.0, bass_sound="acid", duck_level=0.3, drums="four_on_the_floor",
    ),
    "tech_house": Style(
        name="Tech house",
        modes=("Aeolian", "Dorian", "Mixolydian"),
        tempo_slowest=126.0, tempo_fastest=132.0, bass_sound="acid", duck_level=0.3, drums="four_on_the_floor",
    ),
    "trance": Style(
        name="Trance",
        modes=("Aeolian", "Dorian", "Ionian", "Lydian"),
        tempo_slowest=136.0, tempo_fastest=140.0, bass_sound="acid", duck_level=0.25, drums="four_on_the_floor",
    ),
    "melodic_house": Style(
        name="Melodic house",
        modes=("Aeolian", "Dorian", "Ionian", "Lydian"),
        tempo_slowest=118.0, tempo_fastest=124.0, bass_sound="acid", duck_level=0.5, drums="four_on_the_floor",
    ),
    "hardstyle": Style(
        name="Hardstyle",
        modes=("Phrygian", "Aeolian", "Harmonic minor"),
        tempo_slowest= 150.0, tempo_fastest=160.0, bass_sound="acid", duck_level=0.5, drums="four_on_the_floor",
    ),
    "dubstep": Style(
        name="Dubstep",
        modes=("Phrygian", "Aeolian"),
        tempo_slowest=140.0, tempo_fastest=140.0, bass_sound="wobble", duck_level=0.85, drums="half_time",
    ),
}