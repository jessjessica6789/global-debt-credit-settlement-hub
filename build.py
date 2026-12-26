#!/usr/bin/env python3
"""Static site builder: data.csv -> ./dist  (stdlib only).  Render: `python build.py`, publish `dist`."""
import csv, os, json, html, datetime, math, re, shutil, time

BASE_URL = "https://global-debt-credit-settlement-hub.onrender.com"  # locked: never read from env/CLI
B = BASE_URL.rstrip("/")
SRC, OUT = "data.csv", "dist"
TODAY = datetime.date.today().isoformat()
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
# Set to "YYYY-MM-DD" only after a person has really re-checked your rules content.
RULES_REVIEWED_ON = ""
NETWORK = ["nayagarh-fast-leads-hub", "daspalla-fast-leads-hub", "global-rto-onroad-tax-hub",
           "global-land-construction-hub", "global-salary-tax-hub", "global-crypto-tax-hub"]
esc = html.escape

CSS = """:root{--bg:#f3f7f6;--card:#fff;--ink:#102a2c;--mute:#52696b;--line:#cfdedc;--acc:#08706a;--warn:#ffd66b}
[data-theme=dark]{--bg:#0d1f21;--card:#142d30;--ink:#e8f3f1;--mute:#a3bcbc;--line:#2b4a4d;--acc:#4fd1c0}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,sans-serif}
a{color:var(--acc)}main,header,footer{max-width:760px;margin:auto;padding:12px 16px}
h1{font:700 clamp(1.5rem,5vw,2.2rem)/1.2 Georgia,serif}
#bar{background:var(--warn);color:#1c1600;text-align:center;padding:8px}#bar a{color:#1c1600}
.calc{background:var(--card);border:1px solid var(--line);border-top:5px solid var(--acc);border-radius:8px;padding:16px}
input,textarea{width:100%;font:inherit;accent-color:var(--acc)}
output{display:block;font:700 1.4rem Georgia,serif;margin-bottom:8px}
.btn{display:inline-block;background:var(--acc);color:var(--bg);border:0;border-radius:6px;padding:10px 14px;margin:4px 4px 0 0;font:inherit;cursor:pointer;text-decoration:none}
small,.m{color:var(--mute)}ul{padding-left:18px}
dialog{width:min(560px,94vw);background:var(--card);color:var(--ink);border:1px solid var(--line)}"""

JS = r"""(function(){
var D={brand:"Debt Settlement Hub",primary:"",secondary:"",whatsapp:"919827060887",promo:"VIP2026RELIEF",ad:""},P={};
try{if(/[?&]admin=1/.test(location.search))P=JSON.parse(localStorage.getItem("studio")||"{}")}catch(e){}
var C=Object.assign(D,window.SITE_CONFIG||{},P),$=function(i){return document.getElementById(i)};
var fmt=function(n){return "\u20b9"+Math.round(n).toLocaleString("en-IN")};
try{document.documentElement.dataset.theme=localStorage.getItem("theme")||""}catch(e){}
$("brand").textContent=C.brand;
$("today").textContent="Today: "+new Date().toLocaleDateString("en-IN",{day:"numeric",month:"long",year:"numeric"});
if(C.ad)$("ad").innerHTML=C.ad;
function wa(t){return "https://wa.me/"+String(C.whatsapp).replace(/\D/g,"")+"?text="+encodeURIComponent(t)}
function safe(u){return /^https?:\/\//i.test(u)?u:""}
var city=document.body.dataset.city||"your city";
$("rent").href=wa("I want to ask about the partner spot for "+city);
$("theme").onclick=function(){var t=document.documentElement.dataset.theme=="dark"?"light":"dark";document.documentElement.dataset.theme=t;try{localStorage.setItem("theme",t)}catch(e){}};
var c=$("calc");
if(c){var d=$("d"),a=$("a"),t=$("t"),pct=+c.dataset.pct,S="";
 var run=function(){var P0=+d.value,r=a.value/1200,n=+t.value,pay=P0*pct/100,save=P0-pay,
  emi=r?pay*r/(1-Math.pow(1+r,-n)):pay/n;
  $("dv").textContent=fmt(P0);$("av").textContent=a.value+"%";$("tv").textContent=n+" months";
  $("pay").textContent=fmt(pay);$("save").textContent=fmt(save);$("emi").textContent=fmt(emi);
  $("score").textContent=(n+12)+"\u2013"+(n+24)+" months";
  S="Debt estimate for "+city+": debt "+fmt(P0)+", settlement "+fmt(pay)+", possible waiver "+fmt(save)+" (estimate, not an offer). Code "+C.promo;
  $("share").href=wa(S)};
 [d,a,t].forEach(function(e){e.oninput=run});run();
 var el=$("elig");el.href=safe(C.primary)||wa("Please check my debt relief eligibility. City: "+city);
 var rp=$("repair");if(safe(C.secondary)){rp.href=C.secondary;rp.hidden=false}
 $("copy").onclick=function(){var b=this;navigator.clipboard.writeText(S+" "+location.href.split("?")[0]).then(function(){b.textContent="Copied"},function(){prompt("Copy:",S)})};
 $("unlock").onclick=function(){$("pm").textContent=$("code").value.trim().toUpperCase()==String(C.promo).toUpperCase()?"Unlocked: Free Legal Notice Shield and zero consultation fee. Confirm terms with the partner.":"That code is not valid."};
}
function studio(){var g=$("dlg");if(!g){g=document.createElement("dialog");g.id="dlg";document.body.appendChild(g);
 var h="<h2>Owner Studio</h2><p>Preview stays in this browser. To publish, put the downloaded config.js next to build.py and redeploy.</p><p>Site URL (locked): "+document.body.dataset.base+"</p>";
 [["brand","Brand name"],["primary","Debt settlement affiliate link"],["secondary","Credit repair link"],["whatsapp","WhatsApp number"],["promo","Promo code"],["ad","AdSense / banner HTML"]].forEach(function(f){h+="<label>"+f[1]+(f[0]=="ad"?"<textarea id='s_ad'></textarea>":"<input id='s_"+f[0]+"'>")+"</label>"});
 g.innerHTML=h+"<button class='btn' id='pv'>Preview</button><button class='btn' id='dl'>Download config.js</button><button class='btn' id='cl'>Close</button>";
 var keys=["brand","primary","secondary","whatsapp","promo","ad"],get=function(){var o={};keys.forEach(function(k){o[k]=$("s_"+k).value});return o};
 keys.forEach(function(k){$("s_"+k).value=C[k]});
 $("pv").onclick=function(){try{localStorage.setItem("studio",JSON.stringify(get()))}catch(e){}location.search="?admin=1"};
 $("dl").onclick=function(){var l=document.createElement("a");l.href=URL.createObjectURL(new Blob(["window.SITE_CONFIG="+JSON.stringify(get(),null,1)+";\n"],{type:"text/javascript"}));l.download="config.js";l.click()};
 $("cl").onclick=function(){g.close()}}g.showModal()}
$("gear").onclick=studio;if(/[?&]admin=1/.test(location.search))studio();
})();"""

SPEC = json.dumps({"prerender": [{"where": {"and": [{"href_matches": "/*"}, {"not": {"href_matches": "/*\\?*"}}]},
                                  "eagerness": "moderate"}]})
FOOT_LINKS = " | ".join(f'<a href="https://{n}.onrender.com">{n.replace("-", " ").title()}</a>' for n in NETWORK)
REVIEWED = f" Rules reviewed on {RULES_REVIEWED_ON}." if RULES_REVIEWED_ON else ""

PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:url" content="{url}"><link rel="stylesheet" href="/assets/style.css">
<link rel="alternate" type="application/atom+xml" href="{base}/feed.xml">
<script type="application/ld+json">{ld}</script><script type="speculationrules">{spec}</script></head>
<body data-city="{city}" data-base="{base}">
<div id="bar">Legal and debt relief partner spot for {city_label} &mdash; <a id="rent" href="#">Rent this spot</a></div>
<header><a href="/" id="brand">Debt Settlement Hub</a> &nbsp; <a href="/all-guides/page-1.html">All guides</a> <button class="btn" id="theme">Theme</button><br><small id="today"></small><small>{reviewed}</small></header>
<main><h1>{h1}</h1>{body}<div id="ad"></div></main>
<footer><p><small>Estimates only, not legal or financial advice or a lender's offer. Settlement is not guaranteed. A "Settled" status usually lowers your CIBIL score and can stay on your report for years. Missed payments add charges and may lead to legal action. Ask your lender about restructuring first. Some links may earn us a commission.</small></p>
<p>{network}</p><button class="btn" id="gear" aria-label="Owner Studio">&#9881;</button></footer>
<script src="/config.js"></script><script src="/assets/app.js"></script></body></html>"""

CALC = """<p class="m">{intro}</p><section class="calc" id="calc" data-pct="{pct}">
<label>Total unsecured debt: <b id="dv"></b><input type="range" id="d" min="10000" max="{dmax}" step="1000" value="{debt}"></label>
<label>Current APR: <b id="av"></b><input type="range" id="a" min="0" max="{amax}" step="0.1" value="{apr}"></label>
<label>Target term: <b id="tv"></b><input type="range" id="t" min="12" max="48" value="24"></label>
<p>Estimated settlement payout (assumes {pct}% of debt)<output id="pay"></output>Possible waiver, before fees and tax<output id="save"></output>
Monthly EMI if you finance the payout at this APR<output id="emi"></output>Rough time from today to rebuild to 750+ (not guaranteed)<output id="score"></output></p>
<a class="btn" id="elig" rel="sponsored nofollow" href="#">Check Free Debt Relief Eligibility</a><a class="btn" id="share" href="#">Share Quote on WhatsApp</a><button class="btn" id="copy">Copy Settlement Estimate</button>
<a class="btn" id="repair" rel="sponsored nofollow" hidden>Credit repair help</a>
<p><label>VIP promo code<input id="code" placeholder="Enter code"></label><button class="btn" id="unlock">Unlock</button> <span id="pm" role="status"></span></p></section>{related}"""

def render(path, title, h1, desc, body, city=""):
    url = B + path
    ld = json.dumps({"@context": "https://schema.org", "@type": "WebPage", "@id": url, "url": url,
                     "name": title, "dateModified": TODAY}).replace("<", "\\u003c")
    return PAGE.format(title=esc(title), h1=esc(h1), desc=esc(desc), url=url, base=B, ld=ld, spec=SPEC,
                       city=esc(city), city_label=esc(city or "your city"), body=body,
                       reviewed=REVIEWED, network=FOOT_LINKS)

def write(rel, text):
    with open(os.path.join(OUT, rel), "w", encoding="utf-8", buffering=65536) as f:
        f.write(text)

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:80] or "x"

def num(v, default, lo, hi):
    try:
        x = float(re.sub(r"[^0-9.\-]", "", v or ""))
        return min(max(x, lo), hi) if math.isfinite(x) else default
    except ValueError:
        return default

def pick(cols, *names):
    for n in names:
        if n in cols:
            return cols[n]
    return None

def links(items):
    return "<ul>" + "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in items) + "</ul>"

def build():
    start = time.time()
    shutil.rmtree(OUT, ignore_errors=True)
    for d in ("assets", "p", "city", "category", "all-guides"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    write("assets/style.css", CSS)
    write("assets/app.js", JS)
    if os.path.exists("config.js"):
        shutil.copy("config.js", os.path.join(OUT, "config.js"))
    else:
        write("config.js", "window.SITE_CONFIG={};\n")

    pages, cities, cats, top, seen = [], {}, {}, [], set()
    with open(SRC, newline="", encoding="utf-8-sig", errors="replace") as f:
        reader = csv.reader(f)
        head = next(reader, [])
        cols = {h.strip().lower(): i for i, h in enumerate(head)}
        ix = {k: pick(cols, *v) for k, v in {
            "city": ("city", "location"), "debt": ("debt_amount",), "apr": ("current_apr",),
            "pct": ("est_settlement_pct",), "cat": ("category", "debt_type", "loan_type"),
            "title": ("title", "keyword", "page_title"), "slug": ("slug",), "lender": ("lender", "bank")}.items()}
        missing = [k for k in ("city", "debt", "apr", "pct") if ix[k] is None]
        if missing:
            raise SystemExit(f"data.csv is missing columns {missing}. Found: {head}")
        shard = -1
        for row in reader:
            def g(k):
                i = ix[k]
                return row[i].strip() if i is not None and i < len(row) else ""
            city, cat = g("city") or "India", g("cat") or "Unsecured Debt"
            debt = int(num(g("debt"), 100000, 10000, 1e9))
            apr = round(num(g("apr"), 36, 0, 100), 1)
            pct = round(num(g("pct"), 50, 1, 100), 1)
            lender = g("lender")
            title = g("title") or f"{cat} settlement in {city}{' with ' + lender if lender else ''}: Rs {debt:,}"
            base = slug(g("slug") or title)
            s, k = base, 2
            while s in seen:
                s, k = f"{base}-{k}", k + 1
            seen.add(s)
            n = len(pages)
            if n // 5000 != shard:
                shard = n // 5000
                os.makedirs(f"{OUT}/p/{shard}", exist_ok=True)
            path = f"/p/{shard}/{s}.html"
            item = (path, title)
            pages.append(item)
            ci = cities.setdefault(slug(city), (city, []))[1]
            ci.append(item)
            cats.setdefault(slug(cat), (cat, []))[1].append(item)
            top.append((debt, n))
            intro = (f"Estimate for Rs {debt:,} of {cat.lower()} in {city} at {apr}% APR, "
                     f"assuming settlement at {pct}% of the balance. Adjust the sliders to match your case.")
            related = (f'<p><a href="/city/{slug(city)}-1.html">More in {esc(city)}</a> | '
                       f'<a href="/category/{slug(cat)}-1.html">More {esc(cat)} guides</a></p>')
            body = CALC.format(intro=esc(intro), pct=pct, debt=debt, apr=apr, related=related,
                               dmax=max(5000000, debt), amax=max(60, math.ceil(apr)))
            write(path[1:], render(path, title, title, intro, body, city))

    # Paginated hubs: 500 links per page, every page number linked so depth stays low.
    hub_urls = []
    def paginate(prefix, name, items, city=""):
        total = max(1, math.ceil(len(items) / 500))
        for p in range(1, total + 1):
            path = f"{prefix}{p}.html"
            nav = " ".join(f'<a href="{prefix}{i}.html">{i}</a>' for i in range(1, total + 1))
            t = f"{name}, page {p}"
            write(path[1:], render(path, t, t, f"{name}: settlement estimate guides.",
                                   f"<p>{nav}</p>{links(items[(p - 1) * 500:p * 500])}", city))
            hub_urls.append(path)

    paginate("/all-guides/page-", "All guides", pages)
    for s, (name, items) in cities.items():
        paginate(f"/city/{s}-", f"Debt settlement in {name}", items, name)
    for s, (name, items) in cats.items():
        paginate(f"/category/{s}-", f"{name} settlement", items)

    city_index = links((f"/city/{s}-1.html", v[0]) for s, v in sorted(cities.items()))
    cat_index = links((f"/category/{s}-1.html", v[0]) for s, v in sorted(cats.items()))
    directory = " ".join(f'<a href="/all-guides/page-{i}.html">{i}</a>'
                         for i in range(1, math.ceil(len(pages) / 500) + 1))
    write("index.html", render("/", "Debt Settlement, EMI and CIBIL Recovery Estimates",
          "Estimate what settling your debt could cost", "Debt settlement and EMI estimates by city.",
          f"<h2>By debt type</h2>{cat_index}<h2>By city</h2>{city_index}<h2>All guides</h2><p>{directory}</p>"))

    urls = ["/"] + hub_urls + [p for p, _ in pages]
    maps = []
    for i in range(0, len(urls), 5000):
        name = f"sitemap-{i // 5000 + 1}.xml"
        write(name, '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
              + "".join(f"<url><loc>{B}{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls[i:i + 5000])
              + "</urlset>")
        maps.append(name)
    write("sitemap_index.xml", '<?xml version="1.0" encoding="UTF-8"?><sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
          + "".join(f"<sitemap><loc>{B}/{m}</loc><lastmod>{TODAY}</lastmod></sitemap>" for m in maps) + "</sitemapindex>")

    top.sort(reverse=True)
    entries = "".join(f'<entry><title>{esc(pages[n][1])}</title><link href="{B}{pages[n][0]}"/>'
                      f"<id>{B}{pages[n][0]}</id><updated>{NOW}</updated></entry>" for _, n in top[:150])
    write("feed.xml", f'<?xml version="1.0" encoding="UTF-8"?><feed xmlns="http://www.w3.org/2005/Atom"><title>Debt settlement guides</title>'
          f'<id>{B}/</id><link href="{B}/feed.xml" rel="self"/><updated>{NOW}</updated><author><name>Debt Settlement Hub</name></author>{entries}</feed>')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {B}/sitemap_index.xml\nSitemap: {B}/feed.xml\n")
    write("llms.txt", f"# Debt Settlement Hub\n\n> Estimates for debt settlement, EMI and credit recovery by city. "
          f"Not legal or financial advice; settlement is not guaranteed and can lower credit scores.\n\n## Key pages\n"
          f"- [Home]({B}/)\n- [All guides]({B}/all-guides/page-1.html)\n- [Sitemap]({B}/sitemap_index.xml)\n- [Feed]({B}/feed.xml)\n")
    print(f"Built {len(pages):,} guides, {len(hub_urls):,} hub pages, {len(maps)} sitemaps in {time.time() - start:.1f}s")

if __name__ == "__main__":
    build()
