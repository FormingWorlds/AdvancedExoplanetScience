"""Write the figures of a week: ``python -m scripts.figures.build week1 [name ...] [--slides]``.

Without ``--slides`` the images go to ``book/figures``, with it as PDF files to ``slides``.
On the slides the text of a figure is larger by the factor in ``slide_scale.json``.
"""

from __future__ import annotations

import importlib
import sys

from scripts.figures.common import HERE, ROOT, plt, save
from scripts.figures.scale import enlarge, factors


def main() -> None:
    """Write all figures of the week, or only the named ones."""
    week, *names = [a for a in sys.argv[1:] if a != '--slides']
    slides = '--slides' in sys.argv
    for f in sorted((HERE / week).glob('*.py')):
        if not f.stem.startswith('_') and (not names or f.stem in names):
            make = importlib.import_module(f'scripts.figures.{week}.{f.stem}').make
            if slides:
                out = ROOT / 'slides' / week / 'figures' / f'{f.stem}.pdf'
                out.parent.mkdir(parents=True, exist_ok=True)
                fig = enlarge(make(), factors().get(f'{week}/{f.stem}', 1.0))
                fig.savefig(out, dpi=300)
                plt.close(fig)
            else:
                out = save(make)
            print(out.name)


if __name__ == '__main__':
    main()
