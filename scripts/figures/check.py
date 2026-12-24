"""Check each figure: no text on lines or markers, no text on text, no text outside the figure.

Run ``python -m scripts.figures.check [week] [--sheet FILE]`` from the repository root.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import numpy as np
from matplotlib.text import Text

from scripts.figures.common import HERE, plt

INK = 180.0  # darker than this luminance (0 to 255) counts as a line or a marker
MAX_FRACTION = 0.003  # part of the text box that may hold ink
SOLID = 0.85  # above this part the text stands on a filled area on purpose


def picture(fig) -> np.ndarray:
    """Return the luminance of the drawn figure."""
    fig.canvas.draw()
    rgb = np.asarray(fig.canvas.buffer_rgba())[..., :3].astype(float)
    return rgb @ [0.2126, 0.7152, 0.0722]


def check(fig, name: str) -> list[str]:
    """Return the faults of 1 figure."""
    faults = []
    fig.set_dpi(200)
    h, w = picture(fig).shape
    # A hidden label must not move the axes
    fig.set_layout_engine('none')
    texts = [t for t in fig.findobj(Text) if t.get_text().strip() and t.get_visible()]
    ticks = {
        id(t) for ax in fig.axes for t in ax.get_xticklabels(which='both') + ax.get_yticklabels(which='both')
    }
    texts = [t for t in texts if id(t) not in ticks]
    boxes = [Text.get_window_extent(t) for t in texts]
    for t in texts:
        t.set_visible(False)
    bare = picture(fig)
    for t in texts:
        t.set_visible(True)
    for t, b in zip(texts, boxes, strict=True):
        label = t.get_text()[:32].replace('\n', ' ')
        if b.x0 < -1 or b.y0 < -1 or b.x1 > w + 1 or b.y1 > h + 1:
            faults.append(f'{name}: "{label}" leaves the figure')
        # Text on a star or a planet, and text with its own background, may stand on ink
        patch = t.get_bbox_patch()
        if t.get_gid() == 'on-fill' or (patch is not None and patch.get_facecolor()[3] > 0.8):
            continue
        part = bare[max(int(h - b.y1), 0) : int(h - b.y0) + 1, max(int(b.x0), 0) : int(b.x1) + 1]
        ink = (part < INK).mean() if part.size else 0
        if MAX_FRACTION < ink < SOLID and abs(t.get_rotation()) % 90 < 0.1:
            faults.append(f'{name}: "{label}" stands on a line ({ink:.1%})')
    for i, a in enumerate(boxes):
        for j in range(i):
            b = boxes[j]
            dx, dy = min(a.x1, b.x1) - max(a.x0, b.x0), min(a.y1, b.y1) - max(a.y0, b.y0)
            if dx > 1 and dy > 2:
                faults.append(f'{name}: "{texts[i].get_text()[:24]}" overlaps "{texts[j].get_text()[:24]}"')
    return faults


def sheet(items, out: Path) -> None:
    """Write 1 overview image of the figures."""
    from PIL import Image, ImageDraw

    cells = []
    for name, fig in items:
        fig.set_dpi(110)
        fig.canvas.draw()
        im = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3].copy())
        cell = Image.new('RGB', (660, max(im.height + 18, 345)), 'white')
        cell.paste(im, (4, 16))
        ImageDraw.Draw(cell).text((4, 2), name, fill=(200, 0, 0))
        cells.append(cell)
    h = max(c.height for c in cells)
    out_im = Image.new('RGB', (660 * 3, h * ((len(cells) + 2) // 3)), 'white')
    for i, c in enumerate(cells):
        out_im.paste(c, ((i % 3) * 660, (i // 3) * h))
    out_im.save(out)


def main() -> int:
    """Check the figures of all weeks, or of the weeks and names in the arguments."""
    args = sys.argv[1:]
    out = Path(args.pop(args.index('--sheet') + 1)) if '--sheet' in args else None
    want = [a for a in args if a != '--sheet']
    files = [f for f in sorted(HERE.glob('week*/*.py')) if not f.stem.startswith('_')]
    files = [f for f in files if not want or f.parent.name in want or f.stem in want]
    faults, items = [], []
    for f in files:
        fig = importlib.import_module(f'scripts.figures.{f.parent.name}.{f.stem}').make()
        faults += check(fig, f.stem)
        items.append((f.stem, fig))
    plt.rcParams['figure.max_open_warning'] = 0
    print(f'{len(files)} figures, {len(faults)} faults', *faults, sep='\n')
    if out:
        sheet(items, out)
    plt.close('all')
    return bool(faults) or not files


if __name__ == '__main__':
    raise SystemExit(main())
