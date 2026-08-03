from pathlib import Path
from xml.etree import ElementTree as ET


def write_test_score(output_path: Path) -> None:
    """Write a minimal one-measure cello score as MusicXML."""

    score = ET.Element("score-partwise", version="4.0")

    part_list = ET.SubElement(score, "part-list")
    score_part = ET.SubElement(part_list, "score-part", id="P1")
    ET.SubElement(score_part, "part-name").text = "Cello"

    part = ET.SubElement(score, "part", id="P1")
    measure = ET.SubElement(part, "measure", number="1")

    attributes = ET.SubElement(measure, "attributes")
    ET.SubElement(attributes, "divisions").text = "1"

    key = ET.SubElement(attributes, "key")
    ET.SubElement(key, "fifths").text = "0"

    time = ET.SubElement(attributes, "time")
    ET.SubElement(time, "beats").text = "4"
    ET.SubElement(time, "beat-type").text = "4"

    clef = ET.SubElement(attributes, "clef")
    ET.SubElement(clef, "sign").text = "F"
    ET.SubElement(clef, "line").text = "4"

    note = ET.SubElement(measure, "note")
    pitch = ET.SubElement(note, "pitch")
    ET.SubElement(pitch, "step").text = "C"
    ET.SubElement(pitch, "octave").text = "3"
    ET.SubElement(note, "duration").text = "4"
    ET.SubElement(note, "type").text = "whole"

    tree = ET.ElementTree(score)
    ET.indent(tree, space="  ")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    tree.write(
        output_path,
        encoding="utf-8",
        xml_declaration=True,
    )
