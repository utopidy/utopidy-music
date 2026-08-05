from utopidy_music.domain import Duration, Measure, Note, Part, Score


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
                    Measure(notes=notes),
                ],
            ),
        ],
    )

    assert score.title == "Test Score"
    assert len(score.parts) == 1
    assert score.parts[0].instrument == "Cello"
    assert len(score.parts[0].measures) == 1
    assert score.parts[0].measures[0].notes == notes
