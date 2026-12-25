# Mathfolio Ribbon v1.1

Extract the archive and open [the demo](site/index.html) in a browser with JavaScript enabled. The researcher and all eight publications are fictional.

## Edit and preview

1. Edit profile.json as UTF-8 in a text editor. Keep the template identifier unchanged.
2. In the folder containing build.py, run `py -3 build.py` or `python build.py` on Windows, or `python3 build.py` on macOS or Linux. Use Python 3.10 or later. No external packages are needed.
3. Refresh site/index.html. Rebuilding replaces that file, so make changes in the source files.

## Fields

- **Home** uses name, role, institution, institution_url and about. Separate paragraphs with \n. Put a portrait in media, set portrait to its filename and add portrait_alt. Leave portrait empty for initials.
- **Contact** uses email, optional phone, department, department_url, address and profiles. Map each profile label to a full web URL.
- **Publications** uses papers. Give each paper a unique positive integer id, a four-digit numeric year, title, authors, venue and links. Map link labels to full HTTP or HTTPS URLs. Use {} for no links. The year filter updates automatically.
- **Research** needs at least one entry in topics. Set title, heading and summary. Use statement for plain text or Unicode math. For typeset equations, use a figure. Set citation and url for the source. List related paper IDs in each topic’s papers array. Use [] for none.
- **Media** belongs in media. Use filenames only. Set images to pairs such as [["result.png","Description of the theorem"]]. Supported formats include PNG, JPEG, WebP, GIF and trusted SVG. Set animation to standing-wave for interactive string modes or an empty string to disable it. Set video to the filename of your own MP4 or WebM. Prefer short clips since the entire file is embedded.
- **More Info** uses [date, description] rows for education and positions and [date, title, location, URL] rows for events. Use an empty string for a missing URL. Empty arrays hide the corresponding sections. Empty all three to hide More Info. Empty the main papers array and all related paper lists to hide Publications.

## Publish

While demo is true, the page displays a demo notice and requests no indexing. This is not access control. Replace all sample records and media, set demo to false and rebuild. The builder rejects common sample markers and invalid paper references. Check your links, contact details, media permissions and mobile layout. Publish only site/index.html. Keep the editable package for future updates.

## BibTeX

Each publication includes a BibTeX preview, Copy and Download .bib. The builder uses the profile data offline. Separate author names with “ and ”. For precise journal fields or LaTeX math, add an optional bibtex string containing the complete entry to that paper in profile.json. Use a unique citation key. Keep bibtex.py beside build.py.

Use ↓ BibTeX to download all matches in one .bib file. The number shows how many entries will be saved. Clear the search and year filters to export all publications.

## Math in Research and Publications

Use KaTeX in research text, related work and publication titles. Inline delimiters are $...$ and \(...\). Use $$...$$ or \[...\] for a separate equation in a research paragraph. Keep titles inline. In profile.json, double every backslash.

    "summary": "For $u_0 \\in H^1(\\mathbb{R})$, we study $$u_t+u u_x=\\nu u_{xx}.$$"
    "title": "Stability in $L^2(\\mathbb{R})$"

Keep katex.html next to build.py. It contains KaTeX 0.19.2, auto-render, fonts and the MIT notice. The generated page works offline. An explicit bibtex field is kept verbatim.
