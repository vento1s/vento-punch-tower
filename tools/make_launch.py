"""v229 full-screen launch art (python3 tools/make_launch.py art/launch.png)

The launch screen opens on the app icon and grows its round window out to the screen edges. Nothing inside the window
may change on the way (v221-v228 swapped the icon for a redrawn scene: the owner saw the picture shift three times), so
this picture IS the maskable icon's 40x40 grid, cell for cell, carried on outward by the very same rules the maskable icon
uses for its own margin (make_icon.maskable): stone walls to the sides, the dark shaft above, deep lava below.

1 px per cell. The maskable grid's cell (0,0) sits at (OX,OY); the game scales one cell to 12/512 of the icon image."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_icon as M
from PIL import Image

WC, HC = 120, 260          # cells
OX, OY = 40, 100           # where the maskable 40x40 grid sits


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def icon_grid():
    """the shipped maskable icon read back as its 40x40 cells (12px each after a 16px edge) - the art is randomised,
    so it is read from the real file rather than drawn again"""
    mk = Image.open(os.path.join(ROOT, 'icons', 'maskable-512.png')).convert('RGBA')
    g = Image.new('RGBA', (40, 40))
    for cy in range(40):
        for cx in range(40):
            g.putpixel((cx, cy), mk.getpixel((16 + cx * 12 + 6, 16 + cy * 12 + 6)))
    return g


def wall(ax, ay):
    """the icon's own stone-brick formula (make_icon.compose), valid for any cell"""
    mortar = (ay % 4 == 3) or ((ax + (2 if (ay // 4) % 2 else 0)) % 6 == 5)
    return M.hexc('#1c1626' if mortar else ('#2c2438' if (ax + ay) % 5 else '#342a42'))


def lava_top(ax):
    return 28 + round(math.sin(ax * .7) * .8 + math.sin(ax * .23 + 1) * .7)


def extended():
    """the icon's 40x40 cells untouched in the middle; around them the same tower carried on with the icon's own formulas:
    stone walls either side, the dark shaft above with the older brick floors he has already punched through, lava below"""
    b = icon_grid()
    img = Image.new('RGBA', (WC, HC))
    for y in range(HC):
        for x in range(WC):
            mx, my = x - OX, y - OY
            if 0 <= mx < 40 and 0 <= my < 40:              # the icon itself, margin included - never changes
                img.putpixel((x, y), b.getpixel((mx, my)))
                continue
            ax, ay = mx - 4, my - 4                        # art coords
            lt = lava_top(ax)
            if ay >= lt:                                   # lava, all the way across and down
                d = ay - lt
                c = '#ffe27a' if d == 0 else '#ff8a1a' if d < 3 else ('#8a1c10' if (mx * 7 + my * 3) % 11 == 0 else
                    '#c8341a' if d < 22 else '#a82a14' if d < 50 else '#8a1c10')
                img.putpixel((x, y), M.hexc(c))
            elif ax < 0 or ax > 31:                        # stone walls
                img.putpixel((x, y), wall(ax, ay))
            else:                                          # the shaft above the icon
                k = (-ay) // 14 if ay < 0 else 0           # older floors, every 14 rows, dimmer the higher
                yy = (-ay) % 14
                if ay < -4 and 9 <= yy <= 13 and k >= 1:   # a brick floor (5 rows), seen from below
                    r = 13 - yy
                    mortar = r % 3 == 2 or ((ax + (3 if (r // 3) % 2 else 0)) % 6 == 0)
                    h = (M.BRICK[1] if mortar else (M.BRICK[2] if r == 0 else M.BRICK[0])).lstrip('#')
                    dim = max(.3, 1 - .2 * k)
                    img.putpixel((x, y), tuple(int(int(h[i:i + 2], 16) * dim) for i in (0, 2, 4)) + (255,))
                else:
                    img.putpixel((x, y), M.hexc('#0b0811'))
    return img


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'launch.png'
    e = extended()
    # self-check: the middle 40x40 must equal the maskable icon's grid exactly (each cell is 12px there, after a 16px edge)
    g = icon_grid()
    bad = [(cx, cy) for cy in range(40) for cx in range(40) if g.getpixel((cx, cy)) != e.getpixel((OX + cx, OY + cy))]
    assert not bad, f'launch art drifted from the icon at {bad[:5]}'
    e.convert('RGB').save(out, optimize=True)
