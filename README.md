# Exoplanets

Website of the MSc course Exoplanets (WMAS026-05) at the Kapteyn Astronomical Institute, University of Groningen: https://aes.formingworlds.space/

**Coordinator:** Tim Lichtenberg

## Edit a page

The pages are Markdown files in `book/`, one file per week in `book/weeks/`. The menu is in `book/_toc.yml`. A push to `main` builds the site and publishes it; a warning, such as a broken internal link, stops the build.

Everything in this repository is public. Exam material, worksheet solutions before their publication, and planning documents belong in the private course repository. Names, student numbers, and grades of students belong in neither of them.

## Build on your computer

Requires Python 3.12.

```bash
python3.12 -m venv .venv && source .venv/bin/activate
make install
make html       # writes book/_build/html/
```

## Figures and slides

Each figure that was made for the course has a script in `scripts/figures/weekN/` with a function `make()`. The data are in `scripts/figures/data/`. The packages for the scripts include the lab fonts from [fwl-visual-language](https://github.com/FormingWorlds/fwl-visual-language). Run these commands in the main folder of the repository:

```bash
pip install ".[figures]"                                    # once: the packages for the scripts
python -m scripts.figures.week1.planets_per_year            # one figure for the page
python -m scripts.figures.build week1                       # all figures of a week for the page
python -m scripts.figures.build week1 --slides              # the same figures as PDF files for the slides
python -m scripts.figures.check week1                       # find text that overlaps or leaves the figure
python -m scripts.figures.scale week1                       # find how much larger the text can be on the slides
ruff format . && ruff check .                               # keep the style of the code (needs ruff)
```

Figures from papers are images in `book/figures/weekN/`. The caption names the paper, and a comment above the figure gives its number there. Each figure has a line `:alt:` that describes the picture in words for people who use a screen reader.

The slides are LaTeX files, `slides/weekN/weekN.tex`, with the theme in `slides/theme/`. They need LuaLaTeX. The command `latexmk -r ../latexmkrc week1.tex` in `slides/week1/` makes the PDF file. The website offers the copy in `book/_static/slides/`, so replace it after each change.

A page cites a paper by its key in `book/references.bib`, for example `` {cite:t}`Mayor1995` ``. The slides use the same file.

## Look of the site

`book/_static/fwl-jupyterbook.css` and `book/_static/fwl-fonts/` come from [fwl-visual-language](https://github.com/FormingWorlds/fwl-visual-language) and are not edited here. `book/_static/course.css` holds the additions for this course. The course logo is in `book/_static/exoplanets-logo-ink.svg` (for light ground) and `exoplanets-logo-white.svg` (for dark ground). Its letters are outlines of the [Jost](https://github.com/indestructible-type/Jost) typeface, under the SIL Open Font License.

## License

The course material is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Figures from papers and other sources keep their own licences. The caption names the source, and the reference list links to it.
