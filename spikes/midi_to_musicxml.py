from pathlib import Path

from music21 import converter

input_path = Path("spikes/output/cellosample1_basic_pitch.mid")
output_path = Path("spikes/output/cellosample1.musicxml")

score = converter.parse(input_path)

score.write(
    "musicxml",
    fp=output_path,
)

print(f"Wrote {output_path}")
