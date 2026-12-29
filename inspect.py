"""Check the studio presentation contour without modifying the source artwork."""
from pathlib import Path
import xml.etree.ElementTree as ET
import re

root = ET.parse(Path(__file__).with_name("outline.svg")).getroot()
assert root.get("viewBox") == "0 0 498 533"
paths = root.findall("{http://www.w3.org/2000/svg}path")
expected_vertices = (11, 4, 4, 6, 19)
assert len(paths) == len(expected_vertices)
for index, path in enumerate(paths, 1):
    data = path.get("d", "").strip()
    assert re.fullmatch(r"M\s+\d+\s+\d+(?:\s+L\s+\d+\s+\d+)+\s+Z", data)
    numbers = list(map(int, re.findall(r"\d+", data)))
    x, y = numbers[::2], numbers[1::2]
    expected = expected_vertices[index - 1]
    if len(x) != expected:
        raise ValueError(f"Path {index}: expected {expected} vertices, got {len(x)}")
    assert 0 <= min(x) <= max(x) <= 498
    assert 0 <= min(y) <= max(y) <= 533
    print(f"Path {index}: {len(x)} vertices, x {min(x)}–{max(x)}, y {min(y)}–{max(y)}")
