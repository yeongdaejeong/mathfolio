# Mathfolio

Three static website templates for mathematicians and academic researchers. [Open the gallery](https://yeongdaejeong.github.io/mathfolio/) to compare the designs.

| Template source | Live preview | Example website | Guide | Download |
| --- | --- | --- | --- | --- |
| [**Scholar v1.4**](templates/scholar/) | [Sora Vale](https://yeongdaejeong.github.io/mathfolio/templates/scholar/site/?v=1.4) | [Bongsuk Kwon · Scholar](https://yeongdaejeong.github.io/mathfolio/examples/scholar/?v=1.4) | [English](templates/scholar/README.en.md) · [한국어](templates/scholar/README.ko.md) | [ZIP](https://yeongdaejeong.github.io/mathfolio/downloads/Mathfolio-Scholar-v1.4-Portable.zip) |
| [**Monograph v1.3**](templates/monograph/) | [Theo Linden](https://yeongdaejeong.github.io/mathfolio/templates/monograph/site/?v=1.3) | [Bongsuk Kwon · Monograph](https://yeongdaejeong.github.io/mathfolio/examples/monograph/?v=1.3) | [English](templates/monograph/README.en.md) · [한국어](templates/monograph/README.ko.md) | [ZIP](https://yeongdaejeong.github.io/mathfolio/downloads/MathFolio-Monograph-v1.3-Portable.zip) |
| [**Ribbon v1.2**](templates/ribbon/) | [Mira Han](https://yeongdaejeong.github.io/mathfolio/templates/ribbon/site/?v=1.2) | [Bongsuk Kwon · Ribbon](https://yeongdaejeong.github.io/mathfolio/examples/ribbon/?v=1.2) | [English](templates/ribbon/README.en.md) · [한국어](templates/ribbon/README.ko.md) | [ZIP](https://yeongdaejeong.github.io/mathfolio/downloads/Mathfolio-Ribbon-v1.2-Portable.zip) |

The previews use fictional researchers. The three examples feature my advisor, **Professor Bongsuk Kwon** of UNIST. They are design demonstrations, not official university websites.

Open **BibTeX** beside a publication to preview its citation, copy it or download an individual .bib file. Use **↓ BibTeX** near the search controls to download all matching citations in one file, including collapsed results. Clear the search and year filters for the full bibliography. Citations are included in the site and work offline.

KaTeX renders formulas offline in research notes and publication titles. In `profile.json`, use `$L^2$` for inline math and `$$u_t=u_{xx}$$` for a separate equation. Double any backslashes in JSON. Each guide includes examples.

## Latest updates

- All three designs support offline math, individual BibTeX citations and filtered bibliography downloads.
- Scholar places the Contents menu at the lower left on phones and Theme at the upper right.
- The Kwon examples include seven corrected publication titles and one corrected author order. The downloadable templates use fictional profiles.

## Choose a layout

- **Scholar** separates the profile and searchable publications into two pages.
- **Monograph** gives research notes, figures and mathematical results room on the page.
- **Ribbon** presents each section in a horizontal band. The Kwon example includes a Hunter–Saxton animation.

## Make it yours

1. Download one ZIP and extract it. Open `site/index.html` to preview the template.
2. Edit `profile.json` and replace the sample media following the guide for your template.
3. Run `python build.py` in the template folder and publish the contents of `site/`.

Use the fictional profiles as starting points. The professor’s personal details, images and paper excerpts in the examples are separate from the template downloads.
