"""Check the studio presentation contour without modifying the source artwork."""
from pathlib import Path
import xml.etree.ElementTree as ET
import re

root = ET.parse(Path(__file__).with_name("outline.svg")).getroot()
assert root.get("viewBox") == "0 0 498 533"
paths = root.findall("{http://www.w3.org/2000/svg}path")
assert len(paths) == 5
for index, path in enumerate(paths, 1):
    data = path.get("d", "").strip()
    assert re.fullmatch(r"M\s+\d+\s+\d+(?:\s+L\s+\d+\s+\d+)+\s+Z", data)
    numbers = list(map(int, re.findall(r"\d+", data)))
    x, y = numbers[::2], numbers[1::2]
    assert 0 <= min(x) <= max(x) <= 498
    assert 0 <= min(y) <= max(y) <= 533
    print(f"Path {index}: {len(x)} vertices, x {min(x)}–{max(x)}, y {min(y)}–{max(y)}")
