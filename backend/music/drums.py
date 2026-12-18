"""Drum patterns for each style's beat, written as 16-step grids (x = hit, . = silence)."""

DRUM_PATTERNS = {
    "four_on_the_floor": {
        "kick":  "x...x...x...x...",
        "snare": "....x.......x...",
        "hat":   "..x...x...x...x.",
    },
    "half_time": {
        "kick":  "x.........x.....",
        "snare": "........x.......",
        "hat":   "x.x.x.x.x.x.x.x.",
    },
}

def hits(grid: str) -> list[bool]:
    return [cell == "x" for cell in grid]

def drum_hits(name: str) -> dict[str, list[bool]]:
    return {voice: hits(grid) for voice, grid in DRUM_PATTERNS[name].items()}