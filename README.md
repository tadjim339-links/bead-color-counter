# bead-color-counter

A small Python tool that reads a fuse bead / perler grid image (PNG, JPG, or
PDF) and reports how many beads of each colour are on the grid, written as
CSV.

It is the companion to the in-browser
[FuseBeadPatterns](https://fusebeadpatterns.com/) pattern generator: once you
have a printed pattern, run this script to count each colour so you know what
to grab from your stash before you start.

## What it does

- **Reads a grid image** — opens a PNG, JPG, or a one-page PDF of a fuse bead
  / perler grid (Pillow is used for raster formats).
- **Snap each pixel to the nearest brand colour** — works with the same 12
  colours for the `hama` and `perler` brands as the
  [FuseBeadPatterns photo-to-pattern tool](https://fusebeadpatterns.com/en/tools/photo-to-pattern/).
- **Counts beads per colour** — writes a CSV file with one row per colour:
  `colour, r, g, b, count`.

## Quick start

```bash
pip install -r requirements.txt
python bead_counter.py grid.png --colors hama --output counts.csv
python bead_counter.py grid.png --colors perler
```

You can also pipe the result to stdout:

```bash
python bead_counter.py grid.png --colors hama
# colour,r,g,b,count
# Black,0,0,0,128
# White,255,255,255,96
# ...
```

## How it works

The script walks every pixel of the input image, snaps each pixel to the
nearest colour in the chosen brand palette (squared RGB distance), and
increments a per-colour counter. It treats each pixel as one bead, which is
what you want for a printed grid on graph paper.

The tool is deliberately small: it does no smart sampling and no anti-aliasing
correction.

## Run the tests

```bash
pytest test_bead_counter.py
```

## Links

- Pattern generator web tool: <https://fusebeadpatterns.com/en/tools/photo-to-pattern/>
- Browse printable patterns by category: <https://fusebeadpatterns.com/en/categories/>