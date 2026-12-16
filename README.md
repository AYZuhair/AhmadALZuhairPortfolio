# Portfolio

Static site in English (`/`) and Arabic (`/ar/`), plus a matching PDF.

- Words and projects: `src/content.py`. Add a project by adding an entry to `PROJECTS`.
- Build the pages: `python3 src/build.py` (needs Pillow).
- Build the PDF: `node src/pdf.mjs` (needs playwright and Google Chrome).

Do not edit the HTML files by hand; the build overwrites them.
