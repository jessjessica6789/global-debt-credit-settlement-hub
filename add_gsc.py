from pathlib import Path
import re

token = "bNEd929pKWnv3eiyLRpK56n4W0SSEIggL_geAzB2jk4"
tag = f'<meta name="google-site-verification" content="{token}" />'
files = list(Path("dist").rglob("*.html"))
updated = already = repaired = missing = 0

for p in files:
    s = p.read_text(encoding="utf-8")
    if token in s:
        already += 1
        continue

    if re.search(r"<head\b[^>]*>", s, re.I):
        s = re.sub(r"(<head\b[^>]*>)", lambda m: m.group(1) + tag, s, count=1, flags=re.I)
        updated += 1
    elif re.search(r"<html\b[^>]*>", s, re.I):
        s = re.sub(r"(<html\b[^>]*>)", lambda m: m.group(1) + "<head>" + tag, s, count=1, flags=re.I)
        s = re.sub(r"<main\b", "</head><main", s, count=1, flags=re.I)
        repaired += 1
    else:
        missing += 1
        continue

    p.write_text(s, encoding="utf-8")

print("HTML FILES:", len(files))
print("TAG INSERTED:", updated)
print("PAGES REPAIRED:", repaired)
print("ALREADY VERIFIED:", already)
print("UNFIXED:", missing)

if missing:
    raise SystemExit("Some pages still need inspection.")
