# Portfolio

Static site in English (`/`) and Arabic (`/ar/`), plus a matching PDF.

- Words and projects: `src/content.py`. Add a project by adding an entry to `PROJECTS`.
- Build the pages: `python3 src/build.py` (needs Pillow).
- Build the PDF: `node src/pdf.mjs` (needs playwright and Google Chrome).

Do not edit the HTML files by hand; the build overwrites them.

- Logo: `src/logo.py` (vector, traced from the original PNG). The same file holds the timing of the outline the intro draws.
- Intro: `src/start.js` decides whether it plays, `src/intro.js` runs it, the drawing is timed in `DRAW` (`src/logo.py`). It plays on the home page once per visit and again on reload, never with reduced motion.
- Search: titles, descriptions and the questions are in `src/content.py`; structured data, `sitemap.xml` and `llms.txt` are written by the build.
