"""Tiny test for the bead counters."""
import csv
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from bead_counter import load_palette, count, write_csv, PALETTES  # noqa: E402
from PIL import Image  # noqa: E402


def _tmp_grid(tmp_path: Path) -> Path:
    """A 2x2 image: 2 white pixels and 2 black pixels."""
    img = Image.new("RGB", (2, 2))
    img.putpixel((0, 0), (255, 255, 255))
    img.putpixel((1, 0), (0, 0, 0))
    img.putpixel((0, 1), (255, 255, 255))
    img.putpixel((1, 1), (0, 0, 0))
    out = tmp_path / "grid.png"
    img.save(out)
    return out


def test_load_palette_hama() -> None:
    p = load_palette("hama")
    assert "White" in p
    assert "Red" in p


def test_count_basic(tmp_path) -> None:
    img = _tmp_grid(tmp_path)
    palette = load_palette("hama")
    counter = count(img, palette)
    assert counter["White"] == 2
    assert counter["Black"] == 2
    assert counter["Red"] == 0


def test_write_csv(tmp_path) -> None:
    img = _tmp_grid(tmp_path)
    palette = load_palette("perler")
    counter = count(img, palette)
    out = tmp_path / "counts.csv"
    write_csv(counter, palette, out)
    text = out.read_text(encoding="utf-8")
    reader = csv.DictReader(io.StringIO(text))
    rows = {row["colour"]: row for row in reader}
    assert int(rows["White"]["count"]) == 2
    assert int(rows["Black"]["count"]) == 2