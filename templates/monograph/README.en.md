# MathFolio Monograph v1.3 · Portable

## Browser title

The title combines name from profile.json with the active menu label. Scrolling or selecting a section updates it, for example Theo Linden | Home becomes Theo Linden | Research. Research tabs share the Research label.

## Start

1. Extract the complete ZIP. Open [site/index.html](site/index.html) locally to preview the fictional demo. Keep a backup copy.
2. Edit profile.json in UTF-8. Keep template unchanged and demo set to true during editing. Use the original file as a complete example. Do not mix editions.
3. In the folder with build.py, run `py -3 build.py` or `python build.py` on Windows, or `python3 build.py` on macOS/Linux. Use Python 3.10 or newer. No third-party libraries are required.
4. Refresh the browser after a successful build. Generated HTML is overwritten on each build. Edit site/style.css for styling.

## Data

Set name, role, institution, address and email. Phone is optional. Profiles map display labels to full web URLs. Education and positions are arrays of date and description pairs. An event row contains date, title, place and URL. An empty URL means plain text.

Add each paper once to the top-level papers array. Keep a unique positive integer id and a numeric year. Use the exact venue Preprint for unpublished work, otherwise enter journal, volume and pages. The year is printed separately. Use absolute URLs including https://doi.org/ for DOI links, or an empty links object. Remove references from topics before deleting a paper.

```json
{"id":101,"year":2026,"title":"Paper title","authors":"A. Author","venue":"Preprint","links":{"PDF":"https://example.org/paper.pdf"}}
```

## Monograph

Use short, field and edition for the running header. Set edition to "auto" for the visitor’s local year (build year without JavaScript) or a string such as "2026" for a fixed year. Set department, institution_url and about. The first profile link appears next to the email. Set portrait to a filename under site/media or leave it blank for initials. Order topics by tab priority, with the first active. Each topic uses title, heading, summary, images, statement, citation, url and papers.

Set images to pairs such as `[["graph.png","Graph description"],["result.png","Theorem summary"]]`. Put your own files in site/media. PNG, JPEG, WebP and trusted SVG are supported. Remove unused sample media before deployment. Images open at full resolution. Use statement for plain text or leave it empty for a theorem image. There is no TeX renderer. Credit authors, title, venue, year, theorem, figure and page in citation, and use the full source URL in url. The papers array controls Related Work. An empty array hides this block. More expands each publication group beyond three papers. Events are ordered rows such as `[["8 May 2026","Seminar","Seoul",""]]`. Keep the embedded fonts and site/font-license.html together.

## Publish

Replace all sample materials and links. Confirm names, dates, permissions and contact details. Set demo to false and rebuild to remove the notice and noindex tag. Checks catch only some sample strings. Test links, search and mobile layout. Publish only the contents of site/ to a static host with index.html at the root. No server-side Python is required.

If a build fails, check JSON with `python -m json.tool profile.json`. Look for missing quotes, trailing commas and invalid IDs. The browser may still show the last successful build.

## BibTeX

Each publication includes a BibTeX preview, Copy and Download .bib. The builder uses the profile data offline. Separate author names with “ and ”. For precise journal fields or LaTeX math, add an optional bibtex string containing the complete entry to that paper in profile.json. Use a unique citation key. Keep bibtex.py beside build.py.

Use ↓ BibTeX to download all matches in one .bib file. The number shows how many entries will be saved. Clear the search and year filters to export all publications.

## Math in Research and Publications

Use KaTeX in research text, related work and publication titles. Inline delimiters are $...$ and \(...\). Use $$...$$ or \[...\] for a separate equation in a research paragraph. Keep titles inline. In profile.json, double every backslash.

    "summary": "For $u_0 \\in H^1(\\mathbb{R})$, we study $$u_t+u u_x=\\nu u_{xx}.$$"
    "title": "Stability in $L^2(\\mathbb{R})$"

Keep katex.html next to build.py. It contains KaTeX 0.19.2, auto-render, fonts and the MIT notice. The generated page works offline. An explicit bibtex field is kept verbatim.
