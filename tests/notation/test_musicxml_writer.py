from pathlib import Path
from xml.etree import ElementTree as ET

from utopidy_music.domain import Duration, Measure, Note, Part, Score
from utopidy_music.notation.musicxml_writer import MusicXMLWriter


def test_writer_creates_musicxml_with_four_quarter_notes(
    tmp_path: Path,
) -> None:
    score = Score(
        title="Test Score",
        parts=[
            Part(
                instrument="Cello",
                measures=[
                    Measure(
                        notes=[
                            Note("C3", Duration.QUARTER),
                            Note("D3", Duration.QUARTER),
                            Note("E3", Duration.QUARTER),
                            Note("F3", Duration.QUARTER),
                        ],
                    ),
                ],
            ),
        ],
    )

    output_path = tmp_path / "test-score.musicxml"

    MusicXMLWriter().write(score, output_path)

    assert output_path.exists()

    root = ET.parse(output_path).getroot()

    assert root.tag == "score-partwise"
    assert root.findtext("./work/work-title") == "Test Score"
    assert root.findtext("./part-list/score-part/part-name") == "Cello"

    notes = root.findall("./part/measure/note")

    assert len(notes) == 4
    assert [note.findtext("./pitch/step") for note in notes] == [
        "C",
        "D",
        "E",
        "F",
    ]
    assert [note.findtext("./pitch/octave") for note in notes] == [
        "3",
        "3",
        "3",
        "3",
    ]
    assert [note.findtext("./duration") for note in notes] == [
        "1",
        "1",
        "1",
        "1",
    ]
    assert [note.findtext("./type") for note in notes] == [
        "quarter",
        "quarter",
        "quarter",
        "quarter",
    ]
