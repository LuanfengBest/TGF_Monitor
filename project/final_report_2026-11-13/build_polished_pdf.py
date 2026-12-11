#!/usr/bin/env python3
"""Typeset the GitHub Final Report with real Unicode fonts, proper spacing and tables."""
import argparse
import html
import re
from pathlib import Path
from urllib.parse import urljoin
import mistune
from weasyprint import HTML, CSS
from pypdf import PdfReader

BASE = "https://github.com/LuanfengBest/TGF_Monitor/blob/main/project/final_report_2026-11-13/FINAL_REPORT.md"
STYLES = """
@page { size: letter; margin: 0.79in 0.75in 0.75in;
  @top-left { content: "TGF MONITOR  /  FINAL PROJECT REPORT"; color: #64748b; font-size: 8px; letter-spacing: .07em; }
  @top-right { content: "CPSC 4880 / 5880"; color: #64748b; font-size: 8px; }
  @bottom-left { content: "Authorization Auditing with Jev as Final Judge"; color: #64748b; font-size: 7.8px; }
  @bottom-right { content: counter(page); color: #64748b; font-size: 9px; }
}
@page:first { @top-left { content: none; } @top-right { content: none; } }
html { font: 12.2px/1.54 "DejaVu Sans", "Noto Sans", sans-serif; color: #243447; }
.cover { margin: 9px 0 22px; padding: 16px 0 18px; border-bottom: 3px solid #173c5e; }
.eyebrow { text-transform: uppercase; letter-spacing: .13em; font-size: 9px; font-weight: 700; color: #406b89; margin: 0 0 10px; }
.cover h1 { margin: 0 0 11px; font-size: 30px; line-height: 1.19; color: #183450; letter-spacing: -.02em; }
.subtitle { font-size: 14px; color: #45647d; margin: 0 0 10px; }
.authors { color: #263e53; font-weight: 600; margin-bottom: 6px; }
.meta { color: #5f6f7f; font-size: 9px; }
h2 { color: #173d5d; font-size: 19px; font-weight: 700; line-height: 1.32; border-bottom: 1px solid #b9cad5;
     padding-bottom: 5px; margin: 22px 0 10px; break-after: avoid; }
h3 { color: #274f6e; font-size: 15.2px; line-height: 1.35; font-weight: 700; margin: 16px 0 7px; break-after: avoid; }
h4 { color: #274f6e; font-size: 13.5px; margin: 12px 0 6px; break-after: avoid; }
p { margin: 0 0 10.5px; text-align: left; orphans: 3; widows: 3; }
strong { font-weight: 700; color: #1c3247; }
a { color: #17629c; text-decoration: none; overflow-wrap: anywhere; }
li { margin: 0 0 5px; }
ul, ol { padding-left: 18px; margin: 6px 0 12px; }
code, pre { font-family: "DejaVu Sans Mono", monospace; font-size: 10.3px; overflow-wrap: anywhere; }
code { background: #f0f4f8; border-radius: 2px; padding: 0 2px; }
pre { white-space: pre-wrap; padding: 9px 11px; margin: 9px 0 12px; color: #263849; background: #f2f5f8; border-left: 2px solid #8dabbe; }
pre code { background: none; padding: 0; }
blockquote { border-left: 3px solid #b3ccde; color: #3c5369; margin: 9px 0 13px; padding: 2px 12px; }
table { width: 100%; border-collapse: collapse; font-size: 10.2px; line-height: 1.39; margin: 9px 0 14px; table-layout: auto; }
table.wide { table-layout: fixed; font-size: 9.5px; }
table.wide th, table.wide td { padding: 5px 4px; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th, td { padding: 6px; vertical-align: top; text-align: left; border-bottom: 1px solid #dee6ed; overflow-wrap: anywhere; }
th { background: #dce7f0; color: #163852; font-size: 10px; font-weight: 700; }
tbody tr:nth-child(even) { background: #f4f7fa; }
td:first-child, th:first-child { font-weight: 600; }
.report-note { background: #f1f6fa; border-left: 4px solid #52819e; padding: 9px 12px 3px; margin-bottom: 15px; }
.math { font-family: "DejaVu Sans", "Noto Sans", sans-serif; color: #243447; white-space: nowrap; }
sub { font-size: .75em; }
"""

def math_to_html(text):
    def replace(m):
        expression = m.group(1)
        expression = expression.replace(r"\times", "×").replace(r"\Delta", "Δ").replace(r"\geq", "≥").replace(r"\leq", "≤")
        expression = re.sub(r"\\mathrm\{([^}]+)\}", r"\1", expression)
        expression = html.escape(expression, quote=False)
        expression = re.sub(r"_\{([^}]+)\}", lambda x: "<sub>" + x.group(1) + "</sub>", expression)
        return '<span class="math">' + expression + "</span>"
    return re.sub(r"\\\((.*?)\\\)", replace, text, flags=re.S)

def markdown_to_html(source):
    lines = source.splitlines()
    start = next((i for i, line in enumerate(lines) if line.strip() == "## Abstract"), None)
    if start is None:
        raise ValueError("Abstract heading missing")
    header = [line.strip() for line in lines[:start] if line.strip()]
    if len(header) < 5 or not header[0].startswith("# "):
        raise ValueError("Expected title and metadata header")
    title, subtitle, authors, course, update = header[:5]
    title = title[2:]
    parser = mistune.create_markdown(escape=False, plugins=["table", "strikethrough", "url"])
    body = parser(math_to_html("\n".join(lines[start:])))
    # Resolve relative report references to the browsable GitHub files, not a local file URI.
    def rewrite_link(m):
        original = m.group(2)
        if original.startswith(("https://", "http://", "mailto:", "#")):
            return m.group(0)
        return m.group(1) + html.escape(urljoin(BASE, original), quote=True) + m.group(3)
    body = re.sub(r'(<a\s+href=")([^"]+)(")', rewrite_link, body)
    def wide_table(m):
        table = m.group(0)
        return table.replace("<table>", '<table class="wide">', 1) if table.count("<th") >= 5 else table
    body = re.sub(r"<table>.*?</table>", wide_table, body, flags=re.S)
    meta = parser(update)
    if meta.startswith("<p>") and meta.endswith("</p>\n"):
        meta = meta[3:-5]
    cover = (
        '<section class="cover"><div class="eyebrow">Yale University · CPSC 4880/5880 · Course research report</div>'
        f"<h1>{html.escape(title)}</h1><div class='subtitle'>{html.escape(subtitle)}</div>"
        f"<div class='authors'>{html.escape(authors)}</div><div class='meta'>{html.escape(course)}</div>"
        "</section><section class='report-note'><p>" + meta + "</p></section>"
    )
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>' +
            html.escape(title) + '</title></head><body>' + cover + '<main>' + body + '</main></body></html>')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("markdown", type=Path)
    ap.add_argument("pdf", type=Path)
    args = ap.parse_args()
    source = args.markdown.read_text(encoding="utf-8")
    if len(source) < 45000:
        raise ValueError(f"Expected full integrated report, got {len(source)} characters")
    document = HTML(string=markdown_to_html(source), base_url=str(args.markdown.resolve()))
    payload = document.write_pdf(stylesheets=[CSS(string=STYLES)], pdf_identifier="TGF-Report-December-2026")
    args.pdf.parent.mkdir(parents=True, exist_ok=True)
    args.pdf.write_bytes(payload)
    pdf = PdfReader(str(args.pdf))
    extracted = "\n".join(page.extract_text() or "" for page in pdf.pages)
    for phrase in ["Authorization Auditing", "Post-mainline robustness", "Decoding", "Complexity", "Ledger",
                   "Workstream C", "References"]:
        if phrase.casefold() not in extracted.casefold():
            raise ValueError(f"Critical report content missing in output: {phrase}")
    if "\ufffd" in extracted:
        raise ValueError("Unicode replacement glyph in extracted text")
    print(f"Verified {len(pdf.pages)} pages, {len(payload)} bytes, {len(extracted)} extracted characters")

if __name__ == "__main__":
    main()
