import pytest

from utopidy_music.domain import Duration, Measure, Note, Part, Rest, Score


def test_score_contains_cello_measure_with_four_notes() -> None:
    notes = [
        Note(pitch="C3", duration=Duration.QUARTER),
        Note(pitch="D3", duration=Duration.QUARTER),
        Note(pitch="E3", duration=Duration.QUARTER),
        Note(pitch="F3", duration=Duration.QUARTER),
    ]

    score = Score(
        title="Test Score",
        parts=[
            Part(
                instrument="Cello",
                measures=[
                    Measure(events=notes),
                ],
            ),
        ],
    )

    assert score.title == "Test Score"
    assert len(score.parts) == 1
    assert score.parts[0].instrument == "Cello"
    assert len(score.parts[0].measures) == 1
    assert score.parts[0].measures[0].events == notes


def test_measure_calculates_total_beats_for_notes_and_rests() -> None:
    measure = Measure(
        events=[
            Note("C3", Duration.QUARTER),
            Rest(Duration.QUARTER),
            Note("G3", Duration.HALF),
        ],
    )

    assert measure.total_beats == 4


def test_score_rejects_measure_with_five_beats() -> None:
    score = Score(
        title="Invalid Score",
        parts=[
            Part(
                instrument="Cello",
                measures=[
                    Measure(
                        events=[
                            Note("C3", Duration.WHOLE),
                            Note("D3", Duration.QUARTER),
                        ],
                    ),
                ],
            ),
        ],
    )

    with pytest.raises(
        ValueError,
        match="Part 1, measure 1 contains 5 beats; expected 4",
    ):
        score.validate()
