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
    
@dataclass
class Measure:
    notes: list[Note] = field(default_factory=list)


@dataclass
class Part:
    instrument: str
    measures: list[Measure] = field(default_factory=list)


@dataclass
class Score:
    title: str
    parts: list[Part] = field(default_factory=list)
