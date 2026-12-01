"""Build one-page PDF outlines for thesis topics."""

from pathlib import Path

import markdown
from weasyprint import HTML

HERE = Path(__file__).parent

CSS = """
@page { size: A4; margin: 18mm 18mm 16mm 18mm; }
body { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 10pt; line-height: 1.4; color: #222; }
h1 { font-size: 15pt; color: #1d2b44; margin: 0 0 6px 0; border-bottom: 2px solid #8a1c2b; padding-bottom: 4px; }
h2 { font-size: 11pt; color: #1d2b44; margin: 10px 0 4px 0; }
p, li { margin: 3px 0; }
ul { margin: 2px 0 6px 16px; padding: 0; }
em { color: #444; }
strong { color: #1d2b44; }
"""

FILES = [
    ("ai-washing.md", "OnePager_AI_Washing_Nini_Rizhamadze.pdf"),
    ("procurement-corruption.md", "OnePager_Procurement_Corruption_Nini_Rizhamadze.pdf"),
]


def build(src_name: str, out_name: str) -> None:
    body = markdown.markdown((HERE / src_name).read_text(encoding="utf-8"), extensions=["tables"])
    html = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>"
    out = HERE / out_name
    HTML(string=html, base_url=str(HERE)).write_pdf(out)
    print(f"Wrote {out}")


if __name__ == "__main__":
    for src, out in FILES:
        build(src, out)
