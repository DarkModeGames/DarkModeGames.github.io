#!/usr/bin/env python3
"""Draw the tutorials' simple pixel art into assets/tutorial/ (needs Pillow). Original art, free to reuse.

ground.png, hero.png and guard.png came first and are not redrawn here. fallen.png and merchant.png reuse hero.png.
Usage: python3 tools/build_tutorial_art.py
"""
import os
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tutorial")


def save(name, img):
    img.save(os.path.join(OUT, name + ".png"), optimize=True)


def sheet(frames, draw):
    img = Image.new("RGBA", (32 * frames, 32))
    for f in range(frames):
        cell = Image.new("RGBA", (32, 32))
        draw(ImageDraw.Draw(cell), f)
        img.paste(cell, (32 * f, 0))
    return img


def wolf(d, f):
    fur, dark = "#8a8f99", "#565b66"
    d.rectangle((8, 16, 21, 23), fill=fur)            # body
    d.rectangle((19, 11 + f, 26, 18 + f), fill=fur)   # head
    d.rectangle((26, 15 + f, 28, 18 + f), fill=dark)  # snout
    d.polygon([(19, 11 + f), (20, 7 + f), (22, 11 + f)], fill=dark)
    d.point((24, 14 + f), fill="#ffd040")
    d.line((7, 17, 4, 13 + f), fill=dark, width=2)    # tail
    for x in ((9, 18), (11, 20))[f]:
        d.rectangle((x, 23, x + 2, 30), fill=dark)


def bag(d, f):
    d.ellipse((9, 16, 22, 30), fill="#a5713a")
    d.polygon([(13, 18), (11, 12), (20, 12), (18, 18)], fill="#a5713a")
    d.rectangle((12, 16, 19, 17), fill="#5c3a1a")
    d.ellipse((14, 21, 18, 25), fill="#ffd040")


def bolt(d, f):
    d.ellipse((10, 10, 21, 21), fill="#ff7a1a")
    d.ellipse((13 - f, 13, 18 - f, 18), fill="#ffe27a")


def burst(d, f):
    r = 6 + 4 * f
    d.ellipse((16 - r, 16 - r, 15 + r, 15 + r), outline="#ff7a1a", width=4)
    if f < 2:
        d.ellipse((12, 12, 19, 19), fill="#ffe27a")


def icon(name, draw):
    img = Image.new("RGBA", (32, 32), "#20242c")
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, 31, 31), outline="#5a6272")
    draw(d)
    save("icon_" + name, img)


def main():
    save("wolf", sheet(2, wolf))
    save("bag", sheet(1, bag))
    save("bolt", sheet(2, bolt))
    save("burst", sheet(3, burst))
    hero = Image.open(os.path.join(OUT, "hero.png")).convert("RGBA")
    merchant = hero.copy()
    px = merchant.load()
    for y in range(merchant.height):
        for x in range(merchant.width):
            r, g, b, a = px[x, y]
            if a and b > 150 and r < 120:
                px[x, y] = (70, 140, 80, a)
    save("merchant", merchant)
    down = Image.new("RGBA", (32, 32))
    down.paste(hero.crop((0, 0, 32, 32)).rotate(90), (0, 10))
    save("fallen", down)

    icon("punch", lambda d: (d.rectangle((9, 11, 22, 22), fill="#ecc7a6"), [d.line((x, 11, x, 16), fill="#a5795a") for x in (12, 15, 18)]))
    icon("rest", lambda d: (d.polygon([(16, 6), (23, 18), (20, 24), (12, 24), (9, 18)], fill="#ff7a1a"), d.polygon([(16, 14), (19, 20), (16, 24), (13, 20)], fill="#ffe27a"), d.line((7, 26, 24, 26), fill="#a5713a", width=2)))
    icon("bolt", lambda d: (d.ellipse((8, 8, 23, 23), fill="#ff7a1a"), d.ellipse((12, 12, 19, 19), fill="#ffe27a")))
    icon("health", lambda d: (d.ellipse((6, 8, 16, 18), fill="#c83c3c"), d.ellipse((15, 8, 25, 18), fill="#c83c3c"), d.polygon([(6, 14), (25, 14), (16, 26)], fill="#c83c3c")))
    icon("gold", lambda d: (d.ellipse((7, 7, 24, 24), fill="#ffd040"), d.ellipse((11, 11, 20, 20), outline="#a5781a", width=2)))
    icon("sword", lambda d: (d.line((9, 23, 24, 8), fill="#d5dae4", width=3), d.line((8, 17, 15, 24), fill="#a5713a", width=3)))
    icon("bread", lambda d: (d.ellipse((5, 10, 26, 23), fill="#c98a45"), [d.line((x, 12, x + 2, 17), fill="#7d4f20", width=2) for x in (10, 15, 20)]))
    icon("level", lambda d: d.polygon([(16, 5), (19, 13), (27, 13), (21, 18), (23, 26), (16, 21), (9, 26), (11, 18), (5, 13), (13, 13)], fill="#8fd0ff"))
    icon("quest", lambda d: (d.rectangle((14, 6, 17, 19), fill="#ffd040"), d.rectangle((14, 22, 17, 25), fill="#ffd040")))


if __name__ == "__main__":
    main()
