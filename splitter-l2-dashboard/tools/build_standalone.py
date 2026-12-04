"""Bundle index.html + data.js + geo.js (+ optional local copies of the CDN libraries)
into one self-contained HTML file that opens offline, like the OSP Site Repeat dashboard.

Usage: python3 tools/build_standalone.py <out.html> [lib_dir] [--view]
--view: read-only copy with the embedded data; drops Excel import/export, PDF and Adaptive Card
(and the SheetJS / html2pdf libraries they need).
lib_dir holds chart.umd.min.js, xlsx.full.min.js, html2pdf.bundle.min.js (same versions as the CDN tags).
"""
import os, re, sys

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = [a for a in sys.argv[1:] if a != "--view"]
view = "--view" in sys.argv
out = args[0]
lib_dir = args[1] if len(args) > 1 else None
html = open(os.path.join(here, "index.html"), encoding="utf-8").read()

def inline(code):
    return "<script>" + code.replace("</script", "<\\/script") + "</script>"

if view:
    edits = [
        ('<span class="dl">', '<span class="dl" style="display:none">'),
        ('<script src="https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js"></script>', ''),
        ('<script src="https://cdnjs.cloudflare.com/ajax/libs/html2pdf.js/0.10.1/html2pdf.bundle.min.js"></script>', ''),
        (' · ข้อมูลผูกกับรหัส SPT2 จึงคงอยู่เมื่อนำเข้า Excel วันถัดไป', ' · สถานะที่เลือกเก็บในเบราว์เซอร์เครื่องนี้'),
        (' (Export Excel เพื่อส่งต่อ)', ''),
        ('<b>Splitter L2 High Loss Control</b>', '<b>Splitter L2 High Loss Control</b><span class="mode">View only</span>'),
    ]
    for a, b in edits:
        assert a in html, a
        html = html.replace(a, b)

for name in ("data.js", "geo.js"):
    p = os.path.join(here, name)
    tag = f'<script src="{name}"></script>'
    if os.path.exists(p):
        html = html.replace(tag, inline(open(p, encoding="utf-8").read()))
    else:
        print(f"warning: {name} missing, page will ask for an Excel import")
        html = html.replace(tag, "")

if lib_dir:
    for m in re.findall(r'<script src="(https://cdnjs[^"]+/([^/"]+))"></script>', html):
        url, fname = m
        p = os.path.join(lib_dir, fname)
        if os.path.exists(p):
            html = html.replace(f'<script src="{url}"></script>', inline(open(p, encoding="utf-8").read()))
        else:
            print(f"warning: {fname} not in {lib_dir}, keeping CDN link")

open(out, "w", encoding="utf-8").write(html)
print(f"{out}: {os.path.getsize(out)/1048576:.2f} MB")
