from pathlib import Path
from xml.etree import ElementTree as ET

from utopidy_music.domain import Duration, Note, Rest, Score


class MusicXMLWriter:
    """Translate the Utopidy Music domain model into MusicXML."""

    DIVISIONS_PER_QUARTER = 1

    def write(self, score: Score, output_path: Path) -> None:
        score.validate()

        root = ET.Element("score-partwise", version="4.0")

        self._write_title(root, score)
        self._write_part_list(root, score)
        self._write_parts(root, score)

        tree = ET.ElementTree(root)
        ET.indent(tree, space="  ")

        output_path.parent.mkdir(parents=True, exist_ok=True)
        tree.write(
            output_path,
            encoding="utf-8",
            xml_declaration=True,
        )

    def _write_title(self, root: ET.Element, score: Score) -> None:
        work = ET.SubElement(root, "work")
        ET.SubElement(work, "work-title").text = score.title

    def _write_part_list(self, root: ET.Element, score: Score) -> None:
        part_list = ET.SubElement(root, "part-list")

        for part_number, part in enumerate(score.parts, start=1):
            part_id = f"P{part_number}"
            score_part = ET.SubElement(
                part_list,
                "score-part",
                id=part_id,
            )
            ET.SubElement(score_part, "part-name").text = part.instrument

    def _write_parts(self, root: ET.Element, score: Score) -> None:
        for part_number, part_model in enumerate(score.parts, start=1):
            part = ET.SubElement(root, "part", id=f"P{part_number}")

            for measure_number, measure_model in enumerate(
                part_model.measures,
                start=1,
            ):
                measure = ET.SubElement(
                    part,
                    "measure",
                    number=str(measure_number),
                )

                if measure_number == 1:
                    self._write_measure_attributes(measure)

                for event_model in measure_model.events:
                    if isinstance(event_model, Note):
                        self._write_note(
                            measure,
                            event_model.pitch,
                            event_model.duration,
                        )
                    elif isinstance(event_model, Rest):
                        self._write_rest(
                            measure,
                            event_model.duration,
                        )

    def _write_measure_attributes(self, measure: ET.Element) -> None:
        attributes = ET.SubElement(measure, "attributes")

        ET.SubElement(attributes, "divisions").text = str(self.DIVISIONS_PER_QUARTER)

        key = ET.SubElement(attributes, "key")
        ET.SubElement(key, "fifths").text = "0"

        time = ET.SubElement(attributes, "time")
        ET.SubElement(time, "beats").text = "4"
        ET.SubElement(time, "beat-type").text = "4"

        clef = ET.SubElement(attributes, "clef")
        ET.SubElement(clef, "sign").text = "F"
        ET.SubElement(clef, "line").text = "4"

    def _write_note(
        self,
        measure: ET.Element,
        pitch_value: str,
        duration: Duration,
    ) -> None:
        step, octave = self._parse_pitch(pitch_value)

        note = ET.SubElement(measure, "note")
        pitch = ET.SubElement(note, "pitch")

        ET.SubElement(pitch, "step").text = step
        ET.SubElement(pitch, "octave").text = str(octave)
        ET.SubElement(note, "duration").text = str(duration.value)
        ET.SubElement(note, "type").text = duration.name.lower()

    def _write_rest(
        self,
        measure: ET.Element,
        duration: Duration,
    ) -> None:
        note = ET.SubElement(measure, "note")

        ET.SubElement(note, "rest")
        ET.SubElement(note, "duration").text = str(duration.value)
        ET.SubElement(note, "type").text = duration.name.lower()

    def _parse_pitch(self, value: str) -> tuple[str, int]:
        if len(value) != 2:
            raise ValueError(
                f"Unsupported pitch value {value!r}; expected a value such as 'C3'."
            )

        step = value[0].upper()

        if step not in {"A", "B", "C", "D", "E", "F", "G"}:
            raise ValueError(f"Unsupported pitch step: {step!r}")

        try:
            octave = int(value[1])
        except ValueError as error:
            raise ValueError(f"Unsupported pitch octave in {value!r}") from error

        return step, octave
