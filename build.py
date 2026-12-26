#!/usr/bin/env python3
"""Solar ROI static site builder. Offline, stdlib only.  Usage: python build.py
Optional: LIMIT=19000 python build.py   (stay under a host's file-count cap)"""
import csv, json, os, html, re, hashlib, random, math, datetime

BASE = "https://global-commercial-solar-roi-hub.onrender.com"
SITE = "Global & India Rooftop Solar Subsidy, Net-Metering & Payback ROI Calculator Hub (2026)"
WA, COUPON, OUT = "919827060887", "VIP2026SOLAR", "dist"
CHECKED = datetime.date(2026, 12, 26)   # change ONLY after you re-verify rates
SUBSIDY_PAUSED = True                   # MNRE paused new PM Surya Ghar applications, 18 Dec 2026
TODAY = datetime.date.today()
SISTERS = ["nayagarh-fast-leads-hub", "daspalla-fast-leads-hub", "global-courier-pin-hub",
           "global-bank-ifsc-emi-hub", "global-rto-onroad-tax-hub",
           "global-land-construction-hub", "global-wedding-event-cost-hub"]

E = lambda s: html.escape(str(s), quote=True)
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-") or "x" + hashlib.md5(str(s).encode()).hexdigest()[:8]
nice = lambda d: f"{d.day} {d:%B %Y}"
def num(v, d=0.0):
    try:
        x = float(re.sub(r"[^\d.\-]", "", str(v)))
        return x if math.isfinite(x) else d
    except ValueError: return d
def inr(n):
    s = str(int(round(n))); h, t = s[:-3], s[-3:]
    h = re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", h)
    return "₹" + (h + "," if h else "") + t
def write(path, text):
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f: f.write(text)
link = lambda url, text: f'<li><a href="{url}">{E(text)}</a></li>'
ul = lambda items: '<ul class="g">' + "".join(items) + "</ul>"

CSS = """:root{--bg:#f4f8fb;--card:#fff;--ink:#10233f;--line:#cfdbe8;--sun:#ffc93c}
.dark{--bg:#0c1a2e;--card:#142742;--ink:#eaf2fc;--line:#2c466a}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,sans-serif;padding-bottom:76px}
main,header,footer{max-width:760px;margin:auto;padding:12px}a{color:inherit}h1{font-size:1.6rem;line-height:1.25}
.c{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;margin:14px 0}
.ans{border-left:6px solid var(--sun)}label{display:block;margin:8px 0}
input,select{width:100%;padding:10px;font:inherit;background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:8px}
input[type=checkbox]{width:auto}button,.b{display:inline-block;background:#16a34a;color:#fff;border:0;border-radius:8px;padding:11px 16px;font:700 1rem system-ui;text-decoration:none;margin:4px 4px 4px 0;cursor:pointer}
dl{display:grid;grid-template-columns:1fr auto;gap:4px 12px}dd{margin:0;font-weight:700;text-align:right}
table{width:100%;border-collapse:collapse}td,th{border:1px solid var(--line);padding:6px;text-align:left}
.g{columns:2 240px;padding-left:18px}#bar{position:fixed;bottom:0;left:0;right:0;display:flex;gap:8px;padding:8px;background:var(--card)}
#bar a{flex:1;text-align:center}#studio{position:fixed;inset:5%;overflow:auto;z-index:9}
@media print{#bar,header,footer,button,.noprint{display:none!important}}"""

JS = r"""(()=>{const $=i=>document.getElementById(i),B=document.body.dataset,C=window.EMPIRE_CONFIG||{},O=window.EMPIRE_OVERRIDES||{};
const R=Object.assign({},C,(O.byService||{})[B.service],(O.byLocality||{})[B.locality],(O.bySlug||{})[B.slug]);
window.EMPIRE_ACTIVE_WA=String(R.wa||B.defaultWa).replace(/\D/g,'');window.EMPIRE_ACTIVE_PHONE=String(R.phone||window.EMPIRE_ACTIVE_WA).replace(/[^\d+]/g,'');window.EMPIRE_COUPON=R.coupon||'VIP2026SOLAR';
const d=new Date(),p=n=>String(n).padStart(2,'0'),M=d.toLocaleString('en-GB',{month:'long'});
document.querySelectorAll('.live-date').forEach(e=>e.textContent=d.getDate()+' '+M+' '+d.getFullYear());
const tips=['Ask for the panel and inverter warranty in writing.','Check your sanctioned load before choosing a size.','Confirm your DISCOM net-metering rules before paying.','Ask for a shadow analysis of your actual roof.','Compare at least three written quotes.'];
let h=0;for(const ch of (B.slug||'')+d.getFullYear()+p(d.getMonth()+1)+p(d.getDate()))h=(h*31+ch.charCodeAt(0))>>>0;if($('tip'))$('tip').textContent=tips[h%tips.length];
const f=n=>'₹'+Math.round(n).toLocaleString('en-IN');
window.updateLead=()=>{const type=$('ptype')?$('ptype').value:'Solar',when=$('when')?$('when').value:'Not stated';
const m=`🔥 NEW PRIORITY SOLAR & SUBSIDY ENQUIRY — ${$('kw')?$('kw').textContent:''} ${type} in ${B.locality||'my area'}, ${B.landmark||''} (PIN ${B.pincode||'-'}) — Coupon: ${window.EMPIRE_COUPON}\nTimeline: ${when}`;
document.querySelectorAll('.wa').forEach(a=>a.href='https://wa.me/'+window.EMPIRE_ACTIVE_WA+'?text='+encodeURIComponent(m));
document.querySelectorAll('.call').forEach(a=>a.href='tel:+'+window.EMPIRE_ACTIVE_PHONE.replace('+',''));};
function calc(){const bill=+$('bill').value,res=$('conn').value==='res',hy=$('sys').value==='hybrid',t=res?7:9.5;
const kw=Math.max(1,Math.round(bill/t/120*2)/2),gross=kw*((res?60000:45000)+(hy?35000:0));
const sub=res&&$('has').checked?Math.min(kw,2)*30000+Math.max(0,Math.min(kw-2,1))*18000:0,net=gross-sub,save=Math.min(kw*120*t,bill)*.9;
let profit=-net;for(let y=0;y<25;y++)profit+=save*12*(1-.005*y)-gross*.01;if(hy)profit-=2*25000*kw;
const v={billv:f(bill),kw:kw+' kW',gross:f(gross),sub:f(sub),net:f(net),save:f(save),pay:(net/(save*12)).toFixed(1)+' years',profit:f(profit)};for(const k in v)$(k).textContent=v[k];window.updateLead();}
const report=()=>'Solar estimate, '+(B.landmark||'')+'\n'+[...document.querySelectorAll('#out dt')].map(e=>e.textContent+': '+e.nextElementSibling.textContent).join('\n')+'\n'+location.href.split('?')[0];
['bill','conn','sys','has'].forEach(i=>$(i)&&$(i).addEventListener('input',calc));['ptype','when'].forEach(i=>$(i)&&$(i).addEventListener('change',window.updateLead));
if($('copy')){$('copy').onclick=()=>navigator.clipboard.writeText(report()).then(()=>$('copy').textContent='Report copied');$('share').onclick=()=>open('https://wa.me/?text='+encodeURIComponent(report()));}
if($('unlock'))$('unlock').onclick=()=>{open('https://wa.me/?text='+encodeURIComponent('Solar payback calculator: '+location.href.split('?')[0]));setTimeout(()=>{$('code').textContent=window.EMPIRE_COUPON;window.updateLead()},2500)};
if(R.ad&&$('ad'))$('ad').appendChild(document.createRange().createContextualFragment(R.ad));
if(R.affiliate&&/^https:/.test(R.affiliate)&&$('aff'))$('aff').innerHTML='<a class="b" rel="sponsored nofollow" href="'+encodeURI(R.affiliate)+'">Check solar loan / EPC offers (affiliate)</a>';
if(R.siteName&&$('brand'))$('brand').textContent=R.siteName;
try{if(localStorage.theme==='dark')document.documentElement.classList.add('dark')}catch(e){}
$('theme').onclick=()=>{const x=document.documentElement.classList.toggle('dark');try{localStorage.theme=x?'dark':'light'}catch(e){}};
if(new URLSearchParams(location.search).get('admin')==='1'){const keys=['siteName','wa','phone','coupon','ad','affiliate'],m=document.createElement('div');m.id='studio';m.className='c';
m.innerHTML='<h2>⚙ Owner Studio</h2>'+keys.map(k=>'<label>'+k+'<input data-k="'+k+'"></label>').join('')+'<button id="dl">Download Ready config.js</button><button id="x">Close</button>';document.body.appendChild(m);
m.querySelectorAll('input').forEach(i=>i.value=C[i.dataset.k]||'');$('x').onclick=()=>m.remove();
$('dl').onclick=()=>{const o={};m.querySelectorAll('input').forEach(i=>{if(i.value)o[i.dataset.k]=i.value});const a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['window.EMPIRE_CONFIG='+JSON.stringify(o)+';'],{type:'text/javascript'}));a.download='config.js';a.click()};}
window.updateLead();})();"""

def page(path, title, desc, body, crumbs, data=None, faq=None):
    url = BASE + "/" + path
    graph = [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(crumbs)]}]
    graph.append({"@type": "Service", "name": title, "serviceType": "Rooftop solar estimate and enquiry",
                  "areaServed": (data or {}).get("landmark", "India"), "url": url,
                  "provider": {"@type": "Organization", "name": SITE, "url": BASE + "/"}})
    if faq:
        graph.append({"@type": "FAQPage", "dateModified": CHECKED.isoformat(), "mainEntity": [
            {"@type": "Question", "name": faq[0], "acceptedAnswer": {"@type": "Answer", "text": faq[1]}}]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("<", "\\u003c")
    d = {"slug": "", "locality": "", "service": "", "pincode": "", "landmark": "", **(data or {}), "default-wa": WA}
    attrs = " ".join(f'data-{k}="{E(v)}"' for k, v in d.items())
    pause = ('<p class="c ans"><b>Subsidy alert:</b> MNRE paused new PM Surya Ghar applications (announced 18 December 2026). '
             'Check <a href="https://pmsuryaghar.gov.in/">pmsuryaghar.gov.in</a> before counting on a subsidy.</p>') if SUBSIDY_PAUSED else ""
    write(path + "index.html", f'''<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website">
<link rel="alternate" type="application/rss+xml" title="Live Solar Subsidy &amp; Tariff RSS" href="{BASE}/feed.xml"><link rel="stylesheet" href="/app.css">
<script type="application/ld+json">{ld}</script><script type="speculationrules">{{"prerender":[{{"where":{{"href_matches":"/*"}},"eagerness":"moderate"}}]}}</script></head>
<body {attrs}><header><a href="/" id="brand">{E(SITE)}</a> <button id="theme">Dark / Light</button></header><main>
<p>Today: <span class="live-date">{nice(TODAY)}</span>. Rates last checked: {nice(CHECKED)}.</p>{pause}{body}</main>
<footer><p>Estimates only, not a quote. Tariffs, state top-ups and net-metering rules vary.</p><p><a href="/all-guides/">All guides</a> · {" · ".join(f'<a href="https://{s}.onrender.com">{s}</a>' for s in SISTERS)}</p></footer>
<div id="bar"><a class="b call" href="tel:+{WA}">📞 Call Now</a><a class="b wa" href="https://wa.me/{WA}">💬 WhatsApp</a></div>
<script src="/config.js"></script><script src="/app.js"></script></body></html>''')

def calculator(r):
    res = r["res"]; sel = lambda c: " selected" if c else ""
    out = [("Recommended size", "kw", f'{r["kw"]:g} kW'), ("Gross cost", "gross", inr(r["gross"])),
           ("Govt subsidy applied", "sub", inr(r["applied"])), ("Net out-of-pocket", "net", inr(r["gross"] - r["applied"])),
           ("Monthly bill savings", "save", inr(r["save"])), ("Payback", "pay", r["pay"]), ("25-year net profit", "profit", inr(r["profit"]))]
    strike = f'<p>Without subsidy: <s>{inr(r["gross"])}</s></p>' if r["applied"] else ""
    return f'''<section class="c"><h2>Solar payback simulator</h2>
<label>Monthly bill: <b id="billv">{inr(r["bill"])}</b><input id="bill" type="range" min="1500" max="200000" step="500" value="{r["bill"]}"></label>
<label>Connection<select id="conn"><option value="res"{sel(res)}>Residential PM Surya Ghar</option><option value="com"{sel(not res)}>Commercial / Industrial</option></select></label>
<label>System<select id="sys"><option value="grid">On-Grid Net-Metered</option><option value="hybrid">Hybrid with Lithium Battery</option></select></label>
<label><input type="checkbox" id="has"{"" if SUBSIDY_PAUSED else " checked"}> I have an accepted or active subsidy application</label>
<dl id="out">{"".join(f'<dt>{a}</dt><dd id="{b}">{E(c)}</dd>' for a, b, c in out)}</dl>{strike}
<button id="copy">1-Click Copy ROI Report</button><button onclick="window.print()">Print PDF Quote</button><button id="share">Share on WhatsApp</button></section>'''

def prepare(x):
    x = {k: (v or "").strip() for k, v in x.items() if k}
    x["res"] = not re.search(r"commerc|industr|factor|shop|hospital|office|hotel|school", x.get("property_type", ""), re.I)
    x["kw"] = num(x.get("system_kw")) or 3.0
    x["gross"] = num(x.get("gross_cost_inr")) or x["kw"] * (60000 if x["res"] else 45000)
    x["subsidy"] = num(x.get("govt_subsidy_inr")) if x["res"] else 0
    x["applied"] = 0 if SUBSIDY_PAUSED else x["subsidy"]
    x["save"] = num(x.get("monthly_savings_inr")) or x["kw"] * 120 * (7 if x["res"] else 9.5) * .9
    x["bill"] = int(min(200000, max(1500, round(x["save"] / .9 / 500) * 500)))
    net = x["gross"] - x["applied"]
    x["pay"] = f'{net / (x["save"] * 12):.1f} years'
    x["profit"] = sum(x["save"] * 12 * (1 - .005 * y) - x["gross"] * .01 for y in range(25)) - net
    x["city"] = (x.get("district_city") or "India"); x["state"] = x.get("state_country", "")
    x["ck"] = slug(x["city"] + " " + x["state"]); x["pin"] = slug(x.get("pincode") or "na")
    x["title"] = f'{x["kw"]:g} kW {x.get("service") or "Rooftop Solar"} for {x.get("property_type") or "Property"} in {x.get("locality") or x["city"]}, {x["city"]}'
    return x

def landing(r, cities, sizes, allsizes):
    rng = random.Random(r["slug"])
    same = cities[r["ck"]]
    near = [o for o in rng.sample(same, min(4, len(same))) if o is not r][:3]
    pool = sizes[(r["state"], r["kw"])]
    if all(o["ck"] == r["ck"] for o in pool[:200]) and len(pool) <= 200: pool = allsizes[r["kw"]]
    other = {}
    for o in rng.sample(pool, min(40, len(pool))):
        if o["ck"] != r["ck"]: other.setdefault(o["ck"], o)
    mesh = [link(f'/{o["slug"]}/', o["title"]) for o in near + list(other.values())[:3]]
    mesh += [link(f'/city/{r["ck"]}/', f'All solar guides in {r["city"]}'), link(f'/pincode/{r["pin"]}/', f'Solar guides for PIN {r.get("pincode")}')]
    discom = r.get("discom_utility") or "your DISCOM"
    sub = (f'Residential subsidy of up to {inr(r["subsidy"])} depends on an accepted application' if SUBSIDY_PAUSED and r["subsidy"]
           else f'Estimated government subsidy: {inr(r["applied"])}')
    answer = (f'A {r["kw"]:g} kW system costs about {inr(r["gross"])} with {discom}. {sub}. '
              f'Estimated savings are {inr(r["save"])} monthly, with payback in {r["pay"]}.')
    q = r.get("faq_q") or "How is solar payback calculated?"
    a = r.get("faq_a") or "Net cost divided by yearly bill savings."
    body = f'''<h1>{E(r["title"])}</h1><p class="c ans">{E(answer)}</p>{calculator(r)}
<div id="empire-sponsor-slot" class="c noprint"><b>Local Solar EPC / Channel Partner: {E(r["city"])} ke liye listing</b><p>Aap solar installer hain? Is page par apni listing ke liye enquiry karein. (Sponsored slot)</p><a class="b wa" href="https://wa.me/{WA}">Partner enquiry</a><div id="ad"></div><div id="aff"></div></div>
<section class="c noprint"><h2>Book a roof survey or solar loan call</h2><label>1. Property type<select id="ptype">{"".join(f"<option>{E(v)}</option>" for v in dict.fromkeys([r.get("property_type") or "Home", "Home", "Shop", "Hospital", "Factory"]))}</select></label>
<label>2. Installation timeline<select id="when"><option>Within 1 month</option><option>1–3 months</option><option>Just exploring</option></select></label><a class="b wa" href="https://wa.me/{WA}">Send on WhatsApp</a><p>Tip: <span id="tip">Compare at least three written quotes.</span></p></section>
<section class="c noprint"><h2>VIP coupon unlock karein</h2><p>WhatsApp group mein share karein: Free 3D Shadow Analysis + ₹7,500 OFF Solar Installation.</p><button id="unlock">Share karke unlock karein</button> <b id="code">🔒</b></section>
<section class="c"><h2>Check any installer before you pay</h2><table><tr><th>Check</th><th>Registered vendor</th><th>Unregistered dealer</th></tr><tr><td>Listed on national portal</td><td>Yes, verify by name</td><td>No</td></tr><tr><td>Subsidy claim</td><td>Possible if you are eligible</td><td>Not possible</td></tr><tr><td>Warranty and net-metering</td><td>Get it in writing</td><td>Often unclear</td></tr></table></section>
<section class="c"><h2>{E(q)}</h2><p>{E(a)}</p></section><section class="c noprint"><h2>Related guides</h2>{ul(mesh)}</section>'''
    page(f'{r["slug"]}/', r["title"], answer, body,
         [("Home", "/"), (r["city"], f'/city/{r["ck"]}/'), (r["title"], f'/{r["slug"]}/')],
         {"slug": r["slug"], "locality": r.get("locality", ""), "service": r.get("service", ""), "pincode": r.get("pincode", ""), "landmark": r["city"]}, (q, a))

def main():
    rows, seen, cities, pins, sizes, allsizes = [], {"city", "pincode", "all-guides"}, {}, {}, {}, {}
    limit = int(os.environ.get("LIMIT", "0"))
    with open("data.csv", encoding="utf-8-sig", newline="") as f:
        for raw in csv.DictReader(f):
            r = prepare(raw); base = s = slug(r.get("slug") or r["title"]); n = 2
            while s in seen: s = f"{base}-{n}"; n += 1
            seen.add(s); r["slug"] = s; rows.append(r)
            if limit and len(rows) >= limit: break
    for r in rows:
        cities.setdefault(r["ck"], []).append(r); pins.setdefault(r["pin"], []).append(r)
        sizes.setdefault((r["state"], r["kw"]), []).append(r); allsizes.setdefault(r["kw"], []).append(r)
    for i, r in enumerate(rows, 1):
        landing(r, cities, sizes, allsizes)
        if i % 10000 == 0: print(i, "pages")
    urls = [("", "1.0")]
    directory = []
    for kind, groups in (("city", cities), ("pincode", pins)):
        for key, g in groups.items():
            name = f'{g[0]["city"]}, {g[0]["state"]}' if kind == "city" else f'PIN {g[0].get("pincode") or "not listed"}'
            path = f"{kind}/{key}/"; t = f"Rooftop solar cost and payback: {name}"
            page(path, t, t, f"<h1>{E(t)}</h1>" + ul(link(f'/{r["slug"]}/', r["title"]) for r in g),
                 [("Home", "/"), (name, "/" + path)], {"landmark": name})
            urls.append((path, "0.9")); directory.append(link("/" + path, name))
    directory += [link(f'/{r["slug"]}/', r["title"]) for r in rows]
    pages = [directory[i:i + 1000] for i in range(0, len(directory), 1000)]
    nav = ul(link(f"/all-guides/page-{i}.html", f"Directory page {i}") for i in range(1, len(pages) + 1))
    page("all-guides/", "All solar guides", "Directory of all solar guides", "<h1>All solar guides</h1>" + nav,
         [("Home", "/"), ("All guides", "/all-guides/")])
    urls.append(("all-guides/", "0.9"))
    for i, chunk in enumerate(pages, 1):
        write(f"all-guides/page-{i}.html", f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Solar directory {i}</title><link rel="canonical" href="{BASE}/all-guides/page-{i}.html"><link rel="alternate" type="application/rss+xml" title="Live Solar Subsidy &amp; Tariff RSS" href="{BASE}/feed.xml"><link rel="stylesheet" href="/app.css"><main><a href="/all-guides/">All pages</a>{ul(chunk)}</main></html>')
        urls.append((f"all-guides/page-{i}.html", "0.8"))
    urls += [(r["slug"] + "/", "0.8") for r in rows]
    featured, used = [], set()
    for r in random.Random("home").sample(rows, len(rows)):
        if r["ck"] not in used: used.add(r["ck"]); featured.append(r)
        if len(featured) == 30: break
    body = (f"<h1>{E(SITE)}</h1>" + calculator(prepare({"system_kw": "3", "property_type": "Home"}))
            + "<h2>Featured guides</h2>" + ul(link(f'/{r["slug"]}/', r["title"]) for r in featured)
            + "<h2>Cities</h2>" + ul(link(f'/city/{k}/', g[0]["city"]) for k, g in list(cities.items())[:200])
            + "<h2>PIN codes</h2>" + ul(link(f'/pincode/{k}/', g[0].get("pincode") or k) for k, g in list(pins.items())[:200])
            + '<p><a href="/all-guides/">See every city and PIN code</a></p>')
    page("", SITE, "Estimate rooftop solar cost, subsidy status and payback.", body, [("Home", "/")])

    xml = '<?xml version="1.0" encoding="UTF-8"?>\n'; ns = 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'
    names = []
    for i in range(0, len(urls), 10000):
        name = f"sitemap-{i // 10000 + 1}.xml"; names.append(name)
        write(name, xml + f"<urlset {ns}>" + "".join(
            f"<url><loc>{BASE}/{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>" for u, p in urls[i:i + 10000]) + "</urlset>")
    index = xml + f"<sitemapindex {ns}>" + "".join(f"<sitemap><loc>{BASE}/{n}</loc><lastmod>{TODAY}</lastmod></sitemap>" for n in names) + "</sitemapindex>"
    write("sitemap-index.xml", index); write("sitemap.xml", index)
    pub = datetime.datetime.now(datetime.timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
    top = sorted(rows, key=lambda r: (r["res"], -r["save"]))[:300]
    write("feed.xml", xml + f'<rss version="2.0"><channel><title>Solar Subsidy &amp; Tariff Guides</title><link>{BASE}/</link><description>Solar cost and payback guides</description>'
          + "".join(f'<item><title>{E(r["title"])}</title><link>{BASE}/{r["slug"]}/</link><guid>{BASE}/{r["slug"]}/</guid><pubDate>{pub}</pubDate></item>' for r in top) + "</channel></rss>")
    write("robots.txt", "".join(f"User-agent: {b}\nAllow: /\n\n" for b in ["Googlebot", "Bingbot", "OAI-SearchBot", "PerplexityBot", "GPTBot", "*"])
          + f"Sitemap: {BASE}/sitemap-index.xml\nSitemap: {BASE}/feed.xml\n")
    write("llms.txt", f"# {SITE}\n\nRooftop solar estimates (not quotes). Rates checked {CHECKED}.\n\n- {BASE}/all-guides/\n- {BASE}/sitemap-index.xml\n")
    write("_headers", "/*\n  Cache-Control: public, max-age=3600\n  X-Robots-Tag: index, follow\n")
    write("app.css", CSS); write("app.js", JS)
    cfg = open("config.js", encoding="utf-8").read() if os.path.exists("config.js") else "window.EMPIRE_CONFIG={};"
    write("config.js", cfg)
    print(f"Done: {len(rows)} guides, {len(urls)} URLs, {len(names)} sitemaps -> {OUT}/")

if __name__ == "__main__":
    main()
