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

## Look of the site

`book/_static/fwl-jupyterbook.css` and `book/_static/fwl-fonts/` come from [fwl-visual-language](https://github.com/FormingWorlds/fwl-visual-language) and are not edited here. `book/_static/course.css` holds the additions for this course. The course logo is in `book/_static/exoplanets-logo-ink.svg` (for light ground) and `exoplanets-logo-white.svg` (for dark ground). Its letters are outlines of the [Jost](https://github.com/indestructible-type/Jost) typeface, under the SIL Open Font License.

## License

The course material is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Figures from other sources keep their own licences; the captions name them.
