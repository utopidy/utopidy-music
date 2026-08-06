from dataclasses import dataclass, field
from enum import Enum


class Duration(Enum):
    WHOLE = 4
    HALF = 2
    QUARTER = 1


@dataclass(frozen=True)
class Note:
    pitch: str
    duration: Duration


@dataclass(frozen=True)
class Rest:
    duration: Duration


MusicalEvent = Note | Rest


@dataclass
class Measure:
    events: list[MusicalEvent] = field(default_factory=list)

    @property
    def total_beats(self) -> int:
        return sum(event.duration.value for event in self.events)


@dataclass
class Part:
    instrument: str
    measures: list[Measure] = field(default_factory=list)


@dataclass
class Score:
    title: str
    parts: list[Part] = field(default_factory=list)

    def validate(self) -> None:
        expected_beats = 4

        for part_number, part in enumerate(self.parts, start=1):
            for measure_number, measure in enumerate(
                part.measures,
                start=1,
            ):
                if measure.total_beats != expected_beats:
                    raise ValueError(
                        f"Part {part_number}, measure {measure_number} "
                        f"contains {measure.total_beats} beats; "
                        f"expected {expected_beats}"
                    )
