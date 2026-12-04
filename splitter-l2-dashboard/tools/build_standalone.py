"""Bundle index.html + data.js + geo.js (+ optional local copies of the CDN libraries)
into one self-contained HTML file that opens offline, like the OSP Site Repeat dashboard.

Usage: python3 tools/build_standalone.py <out.html> [lib_dir]
lib_dir holds chart.umd.min.js, xlsx.full.min.js, html2pdf.bundle.min.js (same versions as the CDN tags).
"""
import os, re, sys

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1]
lib_dir = sys.argv[2] if len(sys.argv) > 2 else None
html = open(os.path.join(here, "index.html"), encoding="utf-8").read()

def inline(code):
    return "<script>" + code.replace("</script", "<\\/script") + "</script>"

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
