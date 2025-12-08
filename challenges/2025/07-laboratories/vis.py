import main
from PIL import Image, ImageFont, ImageDraw
from pathlib import Path
import os
import sys
from tqdm import tqdm
from collections import defaultdict
from copy import copy


background_colour = (0, 0, 0)
foreground_colour = (255, 255, 255)
selected_colour = (0xB8, 0xBB, 0x26)
scan_colour = (0x45, 0x85, 0x88)

font_size = 6
font = ImageFont.truetype(
    "/usr/share/fonts/truetype/jetbrainsmono/JetBrainsMono-Regular.ttf", font_size
)

frame_dir = Path("frames")
os.makedirs(frame_dir)

frame_counter = 0


def save_frame(img):
    global frame_counter
    frame_counter += 1
    img.save(frame_dir / f"{str(frame_counter).zfill(5)}.png")


def make_image(x, y):
    return Image.new("RGB", (x, y), color=background_colour)


def draw_grid(img, grid):
    draw = ImageDraw.Draw(img)
    for pos in grid:
        if grid[pos] == "^" or grid[pos] == "S":
            draw.rectangle(
                (
                    (pos.x * font_size, pos.y * font_size),
                    ((1 + pos.x) * font_size, (1 + pos.y) * font_size),
                ),
                fill=scan_colour,
            )


def draw_posns(img, posns):
    draw = ImageDraw.Draw(img)
    for pos in posns:
        draw.rectangle(
            (
                (pos.x * font_size, pos.y * font_size),
                ((1 + pos.x) * font_size, (1 + pos.y) * font_size),
            ),
            fill=selected_colour,
        )


def modparse(instr):
    start = None
    res = {}
    for y, line in enumerate(instr.splitlines()):
        for x, char in enumerate(line):
            match char:
                case "S":
                    start = main.Coordinate(x, y)
                    res[main.Coordinate(x, y)] = "S"
                case "^":
                    res[main.Coordinate(x, y)] = "^"
    assert start is not None, "input must include a start position"
    return start, res, y, x


if __name__ == "__main__":
    start, grid, max_y, max_x = modparse(sys.stdin.read().strip())

    img_size_x, img_size_y = (max_x + 1) * font_size, (max_y + 1) * font_size

    img = make_image(img_size_x, img_size_y)
    draw_grid(img, grid)
    save_frame(img)

    beams = {start}
    posns = {start}
    for _ in tqdm(range(max_y + 1)):
        new_beams = set()
        for beam in beams:
            if grid.get(beam + (0, 1)) == "^":
                new_beams.add(beam + (1, 1))
                posns.add(beam + (1, 1))
                new_beams.add(beam + (-1, 1))
                posns.add(beam + (-1, 1))
            else:
                new_beams.add(beam + (0, 1))
                posns.add(beam + (0, 1))
        draw_posns(img, new_beams)
        save_frame(img)

        beams = new_beams
