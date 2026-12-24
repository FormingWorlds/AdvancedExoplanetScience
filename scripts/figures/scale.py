"""Find how much larger the text of each figure can be on the slides.

Run ``python -m scripts.figures.scale week1 [name ...] [--sheet FILE]`` from the repository
root. It makes each figure smaller while the text keeps its size, which has the same effect
as larger text, and keeps the largest factor without a fault of ``check``. The factors are
in ``slide_scale.json``, and ``build --slides`` uses them.
"""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.text import Text

from scripts.figures.check import check, sheet
from scripts.figures.common import HERE, plt

FILE = HERE / 'slide_scale.json'
FACTORS = (1.3, 1.25, 1.2, 1.15, 1.1, 1.05)
GAP = 2.0  # points around a label


def factors() -> dict[str, float]:
    """Return the factor of each figure, by ``week/name``."""
    return json.loads(FILE.read_text()) if FILE.exists() else {}


def enlarge(fig, factor: float):
    """Make the figure smaller by ``factor``, so that its text is larger on the slide."""
    fig.set_size_inches(*(fig.get_size_inches() / factor))
    return fig


def ticks_collide(fig) -> bool:
    """Return whether two labels of the same axis touch each other, or a label leaves the figure."""
    fig.canvas.draw()
    w, h = fig.canvas.get_width_height()
    for ax in fig.axes:
        for axis, k in ((ax.xaxis, 0), (ax.yaxis, 1)):
            lo, hi = sorted(axis.get_view_interval())
            boxes = []
            for tick in axis.get_major_ticks() + axis.get_minor_ticks():
                text = tick.label1
                shown = axis.get_visible() and ax.axison and text.get_visible() and text.get_text().strip()
                if shown and lo <= tick.get_loc() <= hi:
                    boxes.append(text.get_window_extent())
            boxes.sort(key=lambda b: b.p0[k])
            if any(b.p0[k] < a.p1[k] + 2 for a, b in zip(boxes, boxes[1:], strict=False)):
                return True
            if any(b.x0 < -1 or b.y0 < -1 or b.x1 > w + 1 or b.y1 > h + 1 for b in boxes):
                return True
    return False


def tight_places(fig) -> set[tuple]:
    """Return where a label has less than ``GAP`` to another label, to the edge or to its own frame.

    A label is given by its position in the list of all labels, which does not depend on the size.
    """
    fig.canvas.draw()
    w, h = fig.canvas.get_width_height()
    d = GAP * fig.dpi / 72
    texts = fig.findobj(Text)
    b = {i: t.get_window_extent() for i, t in enumerate(texts) if t.get_text().strip() and t.get_visible()}
    out = set()
    for i, a in b.items():
        if min(a.x0, a.y0, w - a.x1, h - a.y1) < d:
            out.add((i, 'edge'))
        for k, c in b.items():
            apart_x = max(a.x0, c.x0) - min(a.x1, c.x1)
            apart_y = max(a.y0, c.y0) - min(a.y1, c.y1)
            if k < i and max(apart_x, apart_y) < d:
                out.add((i, k))
    for n, q in enumerate(fig.findobj(lambda x: isinstance(x, (Rectangle, FancyBboxPatch)))):
        r = q.get_window_extent()
        for i, a in b.items():
            inside = r.x0 < (a.x0 + a.x1) / 2 < r.x1 and r.y0 < (a.y0 + a.y1) / 2 < r.y1
            if inside and min(a.x0 - r.x0, r.x1 - a.x1, a.y0 - r.y0, r.y1 - a.y1) < d:
                out.add((i, 'frame', n))
    return out


def best(make, name: str) -> float:
    """Return the largest factor at which the figure has no fault, and no label gets into a tight place.

    The search halves the list of factors, so it draws each figure at 4 sizes and not at 7.
    """
    fig = make()
    before = tight_places(fig)
    plt.close(fig)
    low, high = 0, len(FACTORS)
    while low < high:
        k = (low + high) // 2
        fig = enlarge(make(), FACTORS[k])
        bad = tight_places(fig) - before or ticks_collide(fig) or check(fig, name)
        plt.close(fig)
        low, high = (k + 1, high) if bad else (low, k)
    return FACTORS[low] if low < len(FACTORS) else 1.0


def main() -> None:
    """Write the factors of a week and, on request, an overview image."""
    args = sys.argv[1:]
    out = Path(args.pop(args.index('--sheet') + 1)) if '--sheet' in args else None
    week, *names = [a for a in args if a != '--sheet']
    found, items = {}, []
    for f in sorted((HERE / week).glob('*.py')):
        if f.stem.startswith('_') or (names and f.stem not in names):
            continue
        make = importlib.import_module(f'scripts.figures.{week}.{f.stem}').make
        found[f'{week}/{f.stem}'] = s = best(make, f.stem)
        print(f'{s:4.2f} {f.stem}', flush=True)
        if out:
            items.append((f'{f.stem} {s}', enlarge(make(), s)))
    FILE.write_text(json.dumps(dict(sorted((factors() | found).items())), indent=1) + '\n')
    if out:
        sheet(items, out)


if __name__ == '__main__':
    main()
