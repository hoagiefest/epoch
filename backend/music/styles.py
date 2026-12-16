"""Styles: presets for each subgenre"""
from music.models import Style

DEFAULT_STYLE = "hard_techno"

STYLES = {
    "hard_techno": Style(
        name="Hard techno",
        modes=("Locrian", "Phrygian", "Aeolian", "Dorian"),
        tempo_slowest=138.0, tempo_fastest=152.0, bass_sound="acid",
    ),
    "tech_house": Style(
        name="Tech house",
        modes=("Aeolian", "Dorian", "Mixolydian"),
        tempo_slowest=126.0, tempo_fastest=132.0, bass_sound="acid",
    ),
    "trance": Style(
        name="Trance",
        modes=("Aeolian", "Dorian", "Ionian", "Lydian"),
        tempo_slowest=136.0, tempo_fastest=140.0, bass_sound="acid",
    ),
    "melodic_house": Style(
        name="Melodic house",
        modes=("Aeolian", "Dorian", "Ionian", "Lydian"),
        tempo_slowest=118.0, tempo_fastest=124.0, bass_sound="acid",
    ),
    "hardstyle": Style(
        name="Hardstyle",
        modes=("Phrygian", "Aeolian", "Harmonic minor"),
        tempo_slowest= 150.0, tempo_fastest=160.0, bass_sound="acid",
    ),
    "dubstep": Style(
        name="Dubstep",
        modes=("Phrygian", "Aeolian"),
        tempo_slowest=140.0, tempo_fastest=140.0, bass_sound="wobble",
    ),
}