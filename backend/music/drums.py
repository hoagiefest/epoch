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
SNARE_ROLL = (
    "x...x...x...x...",
    "x...x...x...x...",
    "x.x.x.x.x.x.x.x.",
    "xxxxxxxxxxxxxxxx",
)

def repeat_bars(drums: dict[str, list[bool]], bars: int) -> dict[str, list[list[bool]]]:
    return {voice: [list(hits) for _ in range(bars)] for voice, hits in drums.items()}

def hits(grid: str) -> list[bool]:
    return [cell == "x" for cell in grid]

def drum_hits(name: str) -> dict[str, list[bool]]:
    return {voice: hits(grid) for voice, grid in DRUM_PATTERNS[name].items()}