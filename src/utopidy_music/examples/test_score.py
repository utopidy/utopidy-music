from utopidy_music.domain import Duration, Measure, Note, Part, Rest, Score


def create_test_score() -> Score:
    return Score(
        title="Utopidy Music Test Score",
        parts=[
            Part(
                instrument="Cello",
                measures=[
                    Measure(
                        events=[
                            Note(
                                pitch="C3",
                                duration=Duration.QUARTER,
                            ),
                            Rest(
                                duration=Duration.QUARTER,
                            ),
                            Note(
                                pitch="G3",
                                duration=Duration.HALF,
                            ),
                        ],
                    ),
                ],
            ),
        ],
    )
