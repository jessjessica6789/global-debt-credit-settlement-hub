from pathlib import Path
import re
token = "bNEd929pKWnv3eiyLRpK56n4W0SSEIggL_geAzB2jk4"
tag = f'<meta name="google-site-verification" content="{token}" />'
root = Path("dist")
files = list(root.rglob("*.html"))
if not files:
    raise SystemExit("ERROR: No HTML pages generated")
fixed = 0
for p in files:
    s = p.read_text(encoding="utf-8", errors="replace")
    if token in s:
        continue
    if re.search(r"<head\b[^>]*>", s, re.I):
        s = re.sub(r"(<head\b[^>]*>)", lambda m: m.group(1) + "\n" + tag, s, count=1, flags=re.I)
    elif re.search(r"<html\b[^>]*>", s, re.I):
        s = re.sub(r"(<html\b[^>]*>)", lambda m: m.group(1) + "\n<head>\n" + tag + "\n</head>", s, count=1, flags=re.I)
    else:
        print("UNFIXED:", p)
        continue
    p.write_text(s, encoding="utf-8")
    fixed += 1
print("HTML PAGES:", len(files))
print("NEW GSC TAGS:", fixed)
if token not in (root / "index.html").read_text(encoding="utf-8", errors="replace"):
    raise SystemExit("ERROR: Homepage GSC tag missing")
print("HOMEPAGE GSC VERIFIED")
