"""Build master-file PDFs from markdown sources."""

from pathlib import Path

import markdown
from markdown.extensions.toc import TocExtension
from weasyprint import HTML

HERE = Path(__file__).parent

CSS = """
@page { size: A4; margin: 20mm 18mm 18mm 18mm;
  @bottom-center { content: counter(page); font-size: 8pt; color: #888; } }
body { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 9.5pt; line-height: 1.38; color: #222; }
h1 { font-size: 16pt; color: #1d2b44; border-bottom: 2px solid #8a1c2b; padding-bottom: 3px; margin-top: 20px; }
h2 { font-size: 11pt; color: #1d2b44; margin-top: 14px; page-break-after: avoid; }
h3 { font-size: 10pt; color: #333; margin-top: 10px; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 6px 0 10px 0; font-size: 8.5pt; }
th { background: #1d2b44; color: white; text-align: left; padding: 4px 5px; }
td { border-bottom: 1px solid #ddd; padding: 4px 5px; vertical-align: top; }
tr:nth-child(even) td { background: #f5f6f8; }
ul, ol { margin: 3px 0; padding-left: 18px; }
li { margin-bottom: 2px; }
p { margin: 4px 0; }
hr { border: none; border-top: 1px solid #ccc; margin: 12px 0; }
code { font-size: 8.5pt; background: #f0f0f0; padding: 0 3px; }
a { color: #1d4f91; word-break: break-all; }
strong { color: #1d2b44; }
"""

FILES = [
    ("procurement-corruption-master.md", "Master_File_Procurement_Corruption.pdf"),
    ("ai-washing-master.md", "Master_File_AI_Washing.pdf"),
]


def build(src: str, out: str) -> None:
    md = markdown.Markdown(extensions=["tables", TocExtension(toc_depth="1-2")])
    body = md.convert((HERE / src).read_text(encoding="utf-8"))
    html = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>"
    HTML(string=html, base_url=str(HERE)).write_pdf(HERE / out)
    print(f"Wrote {HERE / out}")


if __name__ == "__main__":
    for s, o in FILES:
        build(s, o)
