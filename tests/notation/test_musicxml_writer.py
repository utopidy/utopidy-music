from xml.etree import ElementTree as ET

import pytest

from utopidy_music.domain import Duration, Measure, Note, Part, Rest, Score
from utopidy_music.notation.musicxml_writer import MusicXMLWriter


def test_writer_creates_minimal_cello_score(tmp_path) -> None:
    score = Score(
        title="Writer Test",
        parts=[
            Part(
                instrument="Cello",
                measures=[
                    Measure(
                        events=[
                            Note("C3", Duration.QUARTER),
                            Rest(Duration.QUARTER),
                            Note("G3", Duration.HALF),
                        ],
                    ),
                ],
            ),
        ],
    )

    output_path = tmp_path / "writer-test.musicxml"

    MusicXMLWriter().write(score, output_path)

    assert output_path.exists()

    root = ET.parse(output_path).getroot()

    assert root.tag == "score-partwise"
    assert root.attrib["version"] == "4.0"
    assert root.findtext("./work/work-title") == "Writer Test"
    assert root.findtext("./part-list/score-part/part-name") == "Cello"

    measure = root.find("./part/measure")

    assert measure is not None
    assert measure.attrib["number"] == "1"
    assert measure.findtext("./attributes/divisions") == "1"
    assert measure.findtext("./attributes/time/beats") == "4"
    assert measure.findtext("./attributes/time/beat-type") == "4"
    assert measure.findtext("./attributes/clef/sign") == "F"
    assert measure.findtext("./attributes/clef/line") == "4"

    events = measure.findall("./note")

    assert len(events) == 3

    assert events[0].findtext("./pitch/step") == "C"
    assert events[0].findtext("./pitch/octave") == "3"
    assert events[0].findtext("./duration") == "1"
    assert events[0].findtext("./type") == "quarter"

    assert events[1].find("./rest") is not None
    assert events[1].findtext("./duration") == "1"
    assert events[1].findtext("./type") == "quarter"

    assert events[2].findtext("./pitch/step") == "G"
    assert events[2].findtext("./pitch/octave") == "3"
    assert events[2].findtext("./duration") == "2"
    assert events[2].findtext("./type") == "half"


def test_writer_rejects_invalid_pitch_step(tmp_path) -> None:
    score = Score(
        title="Invalid Pitch",
        parts=[
            Part(
                instrument="Cello",
                measures=[
                    Measure(
                        events=[
                            Note("H3", Duration.WHOLE),
                        ],
                    ),
                ],
            ),
        ],
    )

    with pytest.raises(ValueError, match="Unsupported pitch step"):
        MusicXMLWriter().write(score, tmp_path / "invalid.musicxml")


def test_writer_rejects_invalid_pitch_octave(tmp_path) -> None:
    score = Score(
        title="Invalid Octave",
        parts=[
            Part(
                instrument="Cello",
                measures=[
                    Measure(
                        events=[
                            Note("CX", Duration.WHOLE),
                        ],
                    ),
                ],
            ),
        ],
    )

    with pytest.raises(ValueError, match="Unsupported pitch octave"):
        MusicXMLWriter().write(score, tmp_path / "invalid.musicxml")
