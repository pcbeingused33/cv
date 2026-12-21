"""
Build the two one-page CVs (English and Spanish) from their Markdown sources.

    pip install weasyprint markdown
    python build_pdf.py

README.md shows the English CV on GitHub. One column, real text and standard headings,
so applicant tracking systems can read the PDFs.
"""
import os
import sys

import markdown
from weasyprint import CSS, HTML

HERE = os.path.dirname(os.path.abspath(__file__))

STYLESHEET = """
@page {
    size: A4;
    margin: 14mm 15mm 16mm;
    @bottom-right {
        content: "Alex Castillo González · page " counter(page) " of " counter(pages);
        font-family: "DejaVu Sans", sans-serif;
        font-size: 7.2pt;
        color: #8A93A0;
    }
}

:root { --ink: #16191F; --muted: #4E5761; --accent: #24406B; --rule: #D2D8DF; }

body {
    font-family: "DejaVu Sans", "Liberation Sans", Arial, sans-serif;
    font-size: 9.1pt;
    line-height: 1.42;
    color: #16191F;
    margin: 0;
    /* Kerning is what a parser trips over. The renderer tightens pairs like "Ty" and
       "Ta" with a positioning offset, and text extraction reads the offset as a space:
       "TypeScript" comes back as "T ypeScript", "Terraform" as "T erraform", "Tailwind"
       as "T ailwind". An applicant tracking system searching for those exact strings
       finds nothing. The typographic loss at 9pt is invisible; the parsing loss is not. */
    font-kerning: none;
    font-variant-ligatures: none;
}

/* Name.
   The bottom margin is not decorative. With the blocks tight together, PDF text
   extraction emits them on one line and an applicant tracking system reads the
   surname and the job title as a single token — "GonzálezApplied". Enough vertical
   separation makes the extractor break the line. */
h1 {
    font-size: 20pt;
    font-weight: 700;
    letter-spacing: -0.01em;
    margin: 0 0 3mm;
    color: #16191F;
}

/* The title line and the contact line: the two paragraphs before the first rule. */
h1 + p {
    font-size: 10.5pt;
    font-weight: 700;
    color: #24406B;
    margin: 0 0 1.5mm;
    letter-spacing: 0.01em;
}
h1 + p + p {
    font-size: 8.4pt;
    color: #4E5761;
    margin: 0 0 3mm;
    line-height: 1.5;
}

h2 {
    font-size: 10pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: #24406B;
    margin: 5mm 0 2mm;
    padding-bottom: 1mm;
    border-bottom: 0.6pt solid #24406B;
    break-after: avoid;
}

h3 {
    font-size: 9.8pt;
    font-weight: 700;
    color: #16191F;
    margin: 3.5mm 0 0.6mm;
    break-after: avoid;
}

/* The dated line directly under a role or project heading. */
h3 + p {
    font-size: 8.3pt;
    color: #4E5761;
    margin: 0 0 1.2mm;
}

p { margin: 0 0 1.8mm; }

ul { margin: 0 0 2.5mm; padding-left: 4.2mm; }
li { margin-bottom: 1.1mm; }
li::marker { color: #8A93A0; }

a { color: #24406B; text-decoration: none; }

strong { font-weight: 700; color: #16191F; }
em { color: #4E5761; }

code {
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 8.2pt;
    background: #EFF2F5;
    padding: 0 0.6mm;
    border-radius: 1pt;
}

hr { border: none; border-top: 0.5pt solid #D2D8DF; margin: 3.5mm 0 0; }

/* Keep an entry whole: a role split across a page reads as two half-roles. */
h3 { page-break-after: avoid; }
h3 + p + ul, h3 + ul, h3 + p + p { page-break-before: avoid; }
li { page-break-inside: avoid; }
"""

TIGHTENING = """
@page { margin: 11mm 14mm 11mm; @bottom-right { content: none; } }
body { font-size: 9pt; line-height: 1.34; }
h1 { font-size: 19pt; margin-bottom: 2.4mm; }
h2 { margin: 3.2mm 0 1.2mm; }
h3 { font-size: 9.4pt; margin: 2.1mm 0 0.5mm; }
h3 + p { font-size: 9pt; color: #16191F; margin: 0 0 0.9mm; }
p { margin: 0 0 1mm; }
ul { margin: 0 0 1.2mm; }
li { margin-bottom: 0.4mm; }
"""

CVS = {
    "en": ("cv-1page.en.md", "Alex_Castillo_Gonzalez_Software_Developer_1-page.pdf", "Junior Software Engineer"),
    "es": ("cv-1page.es.md", "Alex_Castillo_Gonzalez_Desarrollador_1-pagina_ES.pdf", "Desarrollador de software junior"),
}


def build(lang: str) -> int:
    source, name, title = CVS[lang]
    with open(os.path.join(HERE, source), encoding="utf-8") as handle:
        body = markdown.markdown(handle.read(), extensions=["extra", "sane_lists", "nl2br"])
    document = (
        f"<!doctype html><html lang='{lang}'><head><meta charset='utf-8'>"
        f"<title>Alex Castillo González — {title}</title></head><body>{body}</body></html>"
    )
    rendered = HTML(string=document, base_url=HERE).render(
        stylesheets=[CSS(string=STYLESHEET), CSS(string=TIGHTENING)]
    )
    rendered.write_pdf(os.path.join(HERE, name))
    print(f"{name}: {len(rendered.pages)} page(s)")
    return len(rendered.pages)


if __name__ == "__main__":
    if any([build(lang) != 1 for lang in CVS]):
        sys.exit("each CV must fit on one page")
