from pathlib import Path
import re

token = "bNEd929pKWnv3eiyLRpK56n4W0SSEIggL_geAzB2jk4"
tag = f'<meta name="google-site-verification" content="{token}" />'
files = list(Path("dist").rglob("*.html"))

if not files:
    raise SystemExit("ERROR: No HTML pages generated")

inserted = repaired = existing = failed = 0

for p in files:
    s = p.read_text(encoding="utf-8")
    if token in s:
        existing += 1
    elif re.search(r"<head\b[^>]*>", s, re.I):
        s = re.sub(r"(<head\b[^>]*>)", lambda m: m.group(1) + "\n" + tag, s, count=1, flags=re.I)
        inserted += 1
    elif re.search(r"<html\b[^>]*>", s, re.I):
        s = re.sub(r"(<html\b[^>]*>)", lambda m: m.group(1) + "<head>" + tag + "</head>", s, count=1, flags=re.I)
        repaired += 1
    else:
        failed += 1
        continue
    p.write_text(s, encoding="utf-8")

home = Path("dist/index.html")
if not home.exists() or token not in home.read_text(encoding="utf-8"):
    raise SystemExit("ERROR: Homepage verification tag missing")

print("HTML PAGES:", len(files))
print("TAGS INSERTED:", inserted)
print("PAGES REPAIRED:", repaired)
print("ALREADY VERIFIED:", existing)
print("FAILED:", failed)

if failed:
    raise SystemExit("ERROR: Some HTML pages need inspection")
