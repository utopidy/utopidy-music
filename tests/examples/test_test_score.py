from utopidy_music.domain import Note, Rest
from utopidy_music.examples import create_test_score


def test_create_test_score_builds_expected_cello_score() -> None:
    score = create_test_score()

    assert score.title == "Utopidy Music Test Score"
    assert len(score.parts) == 1

    cello = score.parts[0]

    assert cello.instrument == "Cello"
    assert len(cello.measures) == 1

    measure = cello.measures[0]

    assert measure.total_beats == 4
    assert len(measure.events) == 3
    assert isinstance(measure.events[0], Note)
    assert isinstance(measure.events[1], Rest)
    assert isinstance(measure.events[2], Note)

    score.validate()
