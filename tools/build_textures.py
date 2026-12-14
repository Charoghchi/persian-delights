#!/usr/bin/env python3
"""Persian Delights — texture pipeline.

Turns magenta-keyed AI concept art in tools/raw/*.png into 16x16 Minecraft
item textures in src/main/resources/assets/persian-delights/textures/item/,
and writes an upscaled preview sheet to tools/preview_sheet.png.
"""
from pathlib import Path

import numpy as np
from PIL import Image

try:
    import colorsys
except ImportError:  # pragma: no cover
    colorsys = None

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "tools" / "raw"
OUT = ROOT / "src" / "main" / "resources" / "assets" / "persian-delights" / "textures" / "item"
SHEET = ROOT / "tools" / "preview_sheet.png"

CANVAS = 16
SCALE = 8
NAMES = ["saffron", "barberry", "pistachio", "pomegranate", "date", "rose_water", "sumac"]


def magenta_mask(arr):
    r = arr[..., 0].astype(int)
    g = arr[..., 1].astype(int)
    b = arr[..., 2].astype(int)
    return (r > 100) & (b > 100) & (g < 0.62 * np.minimum(r, b))


def erode(mask, it=1):
    m = mask.copy()
    for _ in range(it):
        p = np.pad(m, 1, constant_values=True)
        m = (p[1:-1, 1:-1] & p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
             & p[:-2, :-2] & p[:-2, 2:] & p[2:, :-2] & p[2:, 2:])
    return m


def despill(arr, fgmask):
    """Replace remaining magenta-ish foreground pixels with neighbour average."""
    mag = magenta_mask(arr) & fgmask
    if not mag.any():
        return arr
    work = arr.astype(float).copy()
    h, w = arr.shape[:2]
    pending = set(zip(*np.where(mag)))
    while pending:
        progressed = False
        rest = set()
        for (y, x) in pending:
            neigh = []
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < h and 0 <= nx < w and fgmask[ny, nx] and (ny, nx) not in pending:
                        neigh.append(work[ny, nx])
            if neigh:
                work[y, x] = np.mean(neigh, axis=0)
                progressed = True
            else:
                rest.add((y, x))
        pending = rest
        if not progressed:
            break
    return np.clip(work, 0, 255).astype(np.uint8)


def process(path, canvas=CANVAS, colors=28):
    arr = np.array(Image.open(path).convert("RGB"))
    bg = erode(magenta_mask(arr), 1)
    fg = ~bg
    arr = despill(arr, fg)
    ys, xs = np.where(fg)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    crop = arr[y0:y1, x0:x1]
    cmask = fg[y0:y1, x0:x1]
    h, w = crop.shape[:2]
    box = canvas - 1
    if w >= h:
        nw, nh = box, max(1, round(box * h / w))
    else:
        nh, nw = box, max(1, round(box * w / h))
    rgb = Image.fromarray(crop).resize((nw, nh), Image.LANCZOS)
    m = Image.fromarray((cmask * 255).astype(np.uint8)).resize((nw, nh), Image.BOX)
    alpha = (np.array(m) > 140).astype(np.uint8) * 255
    rgba = np.dstack([np.array(rgb), alpha])
    out = np.zeros((canvas, canvas, 4), dtype=np.uint8)
    ox, oy = (canvas - nw) // 2, (canvas - nh) // 2
    out[oy:oy + nh, ox:ox + nw] = rgba
    # strict post despill on the downsampled grid: any pinkish OR dark-magenta
    # opaque pixel is pulled to its non-magenta neighbours; if it has none it
    # is dropped. HSV hue 285..345 deg catches the dark magenta fringe that the
    # red+blue brightness test misses.
    for _round in range(4):
        rgbp = out[..., :3].astype(int)
        r_, g_, b_ = rgbp[..., 0], rgbp[..., 1], rgbp[..., 2]
        bright = (r_ > 95) & (b_ > 95) & (g_ < 0.92 * np.minimum(r_, b_))
        mag_hue = np.zeros_like(bright)
        for y in range(canvas):
            for x in range(canvas):
                if out[y, x, 3] == 0:
                    continue
                rr, gg, bb = (out[y, x, :3] / 255.0)
                h, s, v = colorsys.rgb_to_hsv(float(rr), float(gg), float(bb))
                deg = h * 360.0
                if 285.0 <= deg <= 345.0 and s > 0.45 and v > 0.15:
                    mag_hue[y, x] = True
        mag2 = (out[..., 3] > 0) & (bright | mag_hue)
        if not mag2.any():
            break
        ys2, xs2 = np.where(mag2)
        for y, x in zip(ys2.tolist(), xs2.tolist()):
            neigh = []
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < canvas and 0 <= nx < canvas and not mag2[ny, nx] and out[ny, nx, 3] > 0:
                        neigh.append(out[ny, nx, :3].astype(int))
            if neigh:
                out[y, x, :3] = np.mean(neigh, axis=0).astype(np.uint8)
            else:
                out[y, x, 3] = 0
    # drop isolated stray pixels: opaque with no opaque 4-neighbour
    opaque = out[..., 3] > 0
    isolated = np.zeros_like(opaque)
    ys3, xs3 = np.where(opaque)
    for y, x in zip(ys3.tolist(), xs3.tolist()):
        n = 0
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < canvas and 0 <= nx < canvas and opaque[ny, nx]:
                n += 1
        if n == 0:
            isolated[y, x] = True
    out[isolated, 3] = 0
    opaque = out[..., 3] > 0
    if opaque.any():
        pix = out[opaque][:, :3]
        if len(pix) > colors:
            qi = Image.fromarray(pix.reshape(-1, 1, 3)).quantize(colors=colors, method=Image.MEDIANCUT)
            out[opaque, :3] = np.array(qi.convert("RGB")).reshape(-1, 3)
    return Image.fromarray(out)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tiles = []
    for name in NAMES:
        art = process(RAW / f"{name}.png")
        art.save(OUT / f"{name}.png")
        big = art.resize((CANVAS * SCALE, CANVAS * SCALE), Image.NEAREST)
        bg = Image.new("RGBA", big.size, (40, 44, 52, 255))
        bg.alpha_composite(big)
        tiles.append(bg)
    tw = CANVAS * SCALE
    sheet = Image.new("RGBA", (len(tiles) * (tw + 16) + 16, tw + 32), (28, 30, 36, 255))
    for i, t in enumerate(tiles):
        sheet.paste(t, (16 + i * (tw + 16), 16))
    sheet.save(SHEET)
    print("wrote", len(tiles), "textures to", OUT)
    print("sheet:", SHEET)


if __name__ == "__main__":
    main()
