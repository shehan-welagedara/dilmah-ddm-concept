"""Dilmah rebrand concept website, v3: tea-first, with separate desktop and mobile designs.

Desktop (>= 900px) and mobile (< 900px) each have their own header, navigation, home hero
and footer markup. Inner pages share content but use separate layouts per view.

Images: each photo slot first tries assets/img/gemini/<slot>.jpg (your Gemini images) and
falls back to a free Unsplash photo. Tea packs are drawn in CSS, so they are always crisp.
"""
import os

U = "https://images.unsplash.com/"
SLOTS = {
    "hero":            U + "photo-1544015759-237f87d55ef3?auto=format&fit=crop&w=2000&q=70",
    "lineup":          U + "photo-1596371570325-95602c930e6e?auto=format&fit=crop&w=1800&q=70",
    "two-leaves-bud":  U + "photo-1567922045116-2a00fae2ed03?auto=format&fit=crop&w=1200&q=70",
    "family-morning":  U + "photo-1627876680184-8321955799af?auto=format&fit=crop&w=1200&q=70",
    "evening-reset":   U + "photo-1647330503232-77fc20c12375?auto=format&fit=crop&w=1200&q=70",
    "healthy-routine": U + "photo-1627435601361-ec25f5b1d0e5?auto=format&fit=crop&w=1200&q=70",
    "corporate-gifts": U + "photo-1593522427820-c35045888f11?auto=format&fit=crop&w=1400&q=70",
    "blog-brewing":    U + "photo-1518881922778-bacb4debc3d7?auto=format&fit=crop&w=1200&q=70",
    "blog-ginger":     U + "photo-1627876680184-8321955799af?auto=format&fit=crop&w=1200&q=70",
    "blog-iced":       U + "photo-1627435601361-ec25f5b1d0e5?auto=format&fit=crop&w=1200&q=70",
}
CREDITS = ("Fallback photos from Unsplash by Jerry Kavan, Steffen Bertram, Maddi Bazzocco, Laårk Boshoff, "
           "Jhunelle Francis Sardido, Customerbox, Sixteen Miles Out and Aniketh Kanukurthi.")

def img(r, slot, alt, cls="", eager=False):
    fb = SLOTS[slot]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="{r}assets/img/gemini/{slot}.jpg" alt="{alt}" {load} decoding="async" '
            f'onerror="this.onerror=null;this.src=\'{fb}\'">')

TEAS = {
 "everyday": dict(name="Everyday", sub="Premium Ceylon Tea", count="100 tea bags", moment="Morning, with family",
   short="Morning", head="100 cups of the same trusted taste.",
   line="Bright, medium-strength Ceylon black tea in a family pack of 100.",
   facts=["100 tea bags", "Bright, medium strength", "Plain or with milk"], href="shop/everyday.html", slot="family-morning"),
 "exceptional": dict(name="Exceptional", sub="Relax &amp; Gift", count="Gift collection", moment="Evening wind-down",
   short="Evening", head="Your five-minute reset.",
   line="Hand-picked teas and infusions for a calm end to the day, or a gift.",
   facts=["Jasmine, chamomile, gourmet black", "Gift-ready box", "Hand-picked teas"], href="shop/exceptional.html", slot="evening-reset"),
 "green": dict(name="Green Tea", sub="Natural · 5 flavours", count="No added sugar", moment="Through the day",
   short="Daytime", head="0 sugar. 100% natural.",
   line="Ceylon green tea in five natural flavours, with nothing added.",
   facts=["Pure, jasmine, lemongrass, mint, ginger", "No added sugar", "70–80°C · 2–3 min"], href="shop/green-wellness.html", slot="healthy-routine"),
}

def pack(r, key, cls=""):
    t = TEAS[key]
    return (f'<div class="pack pk-{key} {cls}" aria-hidden="true"><i class="pk-band"></i>'
            f'<img src="{r}assets/img/dilmah-mark-reverse.svg" alt=""><b class="pk-brand">Dilmah</b>'
            f'<span class="pk-name">{t["name"]}</span><span class="pk-sub">{t["sub"]}</span>'
            f'<span class="pk-count">{t["count"]}</span><span class="pk-foot">Pure Ceylon · Packed at source</span></div>')

ICON = {
 "home": '<path d="M3 11 12 4l9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
 "teas": '<path d="M4 9h13v5a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6zM17 10h1.5a2.5 2.5 0 0 1 0 5H17M8 3c0 1.5 1 1.5 1 3M12 3c0 1.5 1 1.5 1 3"/>',
 "moments": '<path d="M5 4h11l3 3v13H5zM9 10h7M9 14h7M9 18h4"/>',
 "buy": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
}
def icon(k): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'

DNAV = [("teas.html", "Our Teas", "Teas"), ("our-story.html", "Our Story", "Story"),
        ("tea-moments/index.html", "Tea Moments", "Moments"), ("corporate-gifting.html", "Gifting", "Gifting")]
MNAV = [("index.html", "Home", "home"), ("teas.html", "Teas", "teas"),
        ("tea-moments/index.html", "Moments", "moments"), ("where-to-buy.html", "Buy", "buy")]

def page(path, title, desc, body, current=None, tone=""):
    r = "../" * path.count("/")
    dmap = {"Teas": "Teas", "Our Story": "Story", "Moments": "Moments", "Gifting": "Gifting"}
    dl = "".join(f'<a href="{r}{h}"{" aria-current=page" if dmap.get(current) == k else ""}>{l}</a>' for h, l, k in DNAV)
    ml = "".join(f'<a href="{r}{h}"{" aria-current=page" if current == l else ""}>{icon(k)}<span>{l}</span></a>' for h, l, k in MNAV)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#FAF6EE">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{r}assets/img/posts/B1.jpg">
<link rel="icon" href="{r}assets/img/dilmah-mark.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/fraunces-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css?v=4">
<script>document.documentElement.classList.add('js')</script>
<script src="{r}assets/site.js?v=4" defer></script>
</head>
<body class="{tone}">
<a class="skip" href="#main">Skip to content</a>

<header class="dh only-d">
<div class="wrap dh-in">
<a class="brand" href="{r}index.html" aria-label="Dilmah concept, home"><img src="{r}assets/img/dilmah-logo-primary.svg" alt="Dilmah"></a>
<nav aria-label="Main">{dl}</nav>
<a class="btn sm" href="{r}where-to-buy.html">Where to buy</a>
</div></header>

<header class="mh only-m">
<a class="brand" href="{r}index.html" aria-label="Dilmah concept, home"><img src="{r}assets/img/dilmah-logo-primary.svg" alt="Dilmah"></a>
<a class="mh-link" href="{r}our-story.html">Our story</a>
</header>

<main id="main">
{body}
</main>

<footer class="df only-d"><div class="wrap">
<div class="df-top">
<div><img src="{r}assets/img/dilmah-logo-primary-reverse.svg" alt="Dilmah" style="height:40px"><p class="df-tag">Pure Ceylon. <em>Purpose</em> in every cup.</p></div>
<div class="df-cols">
<div><h4>Teas</h4><a href="{r}shop/everyday.html">Everyday</a><a href="{r}shop/exceptional.html">Exceptional</a><a href="{r}shop/green-wellness.html">Green Tea</a></div>
<div><h4>Discover</h4><a href="{r}our-story.html">Our Story</a><a href="{r}tea-moments/index.html">Tea Moments</a><a href="{r}tea-moments/brewing-guide.html">Brewing guide</a></div>
<div><h4>Help</h4><a href="{r}where-to-buy.html">Where to buy</a><a href="{r}corporate-gifting.html">Corporate gifting</a><a href="{r}contact.html">Contact</a></div>
</div></div>
<p class="legal">Student concept by Shehan Welagedara for the SLIM Diploma in Digital Marketing (DDM I 2026, Part II). Not affiliated with or endorsed by Dilmah Ceylon Tea Company PLC; Dilmah is its trademark, used here for academic analysis only. Nothing is sold on this site. {CREDITS}</p>
</div></footer>

<footer class="mf only-m">
<img src="{r}assets/img/dilmah-logo-primary-reverse.svg" alt="Dilmah" style="height:32px">
<div class="mf-links"><a href="{r}our-story.html">Our Story</a><a href="{r}corporate-gifting.html">Gifting</a><a href="{r}tea-moments/brewing-guide.html">Brewing</a><a href="{r}contact.html">Contact</a></div>
<p class="legal">Student concept for the SLIM DDM I 2026 assignment. Not affiliated with Dilmah Ceylon Tea Company PLC. Nothing is sold here. {CREDITS}</p>
</footer>

<nav class="tabbar only-m" aria-label="Quick">{ml}</nav>
</body>
</html>
"""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(html)

def header(r, slot, crumbs, label, h1, lead):
    return f"""<section class="ph"><div class="wrap ph-in">
<div class="ph-text"><p class="crumbs">{crumbs}</p><p class="label">{label}</p><h1>{h1}</h1><p class="lead">{lead}</p></div>
<div class="ph-img">{img(r, slot, "", "", True)}</div></div></section>"""

# ================================================================ HOME
r = ""
keys = list(TEAS)
d_tabs = "".join(f'<button role="tab" aria-selected="{str(i==0).lower()}" data-pick="{k}"><b>{TEAS[k]["short"]}</b><span>{TEAS[k]["moment"]}</span></button>' for i, k in enumerate(keys))
d_panels = "".join(f"""<div class="dp" data-panel="{k}"{'' if i==0 else ' hidden'}>
<h2>{t["head"]}</h2><p class="dp-line">{t["line"]}</p>
<ul class="facts">{''.join(f'<li>{f}</li>' for f in t["facts"])}</ul>
<p class="cta"><a class="btn t-{k}" href="{t["href"]}">Explore {t["name"]} <span aria-hidden="true">→</span></a><a class="btn ghost" href="where-to-buy.html">Where to buy</a></p></div>"""
 for i, (k, t) in enumerate(TEAS.items()))
d_stage = "".join(f'<a class="slot{" on" if i == 0 else ""}" data-pos="{[0, 1, -1][i]}" href="{TEAS[k]["href"]}" data-pick="{k}" aria-label="{TEAS[k]["name"]}">{pack(r, k)}</a>' for i, k in enumerate(keys))

m_tabs = "".join(f'<button aria-pressed="{str(i==0).lower()}" data-go="{k}">{TEAS[k]["short"]}</button>' for i, k in enumerate(keys))
m_cards = "".join(f"""<article class="mc t-{k}" id="m-{k}" data-card="{k}">
<p class="mc-moment">{t["moment"]}</p>
<div class="mc-pack">{pack(r, k)}</div>
<h2>{t["head"]}</h2><p>{t["line"]}</p>
<a class="btn block" href="{t["href"]}">Explore {t["name"]} →</a></article>""" for i, (k, t) in enumerate(TEAS.items()))

page("index.html", "Dilmah Tea – Pure Ceylon Tea for Every Moment | Sri Lanka",
 "Dilmah tea: pure, single-origin Ceylon tea grown and packed in Sri Lanka. Everyday family packs, Exceptional gifts and natural green tea.",
f"""
<section class="dhero only-d" data-picker data-active="everyday">
<div class="wrap dhero-in">
<div class="dhero-text">
<p class="label">Pure Ceylon tea · Sri Lanka · since 1988</p>
<h1>A cup for every <em>moment</em> of your day.</h1>
<div class="picker" role="tablist" aria-label="When do you drink tea?">{d_tabs}</div>
{d_panels}
</div>
<div class="stage">{d_stage}<div class="plinth"></div></div>
</div></section>

<section class="mhero only-m" data-carousel>
<p class="label">Pure Ceylon tea · since 1988</p>
<h1>A cup for every <em>moment.</em></h1>
<div class="mtabs" role="group" aria-label="Choose your moment">{m_tabs}</div>
<div class="mtrack">{m_cards}</div>
</section>

<section class="sec"><div class="wrap fresh">
<div class="fresh-img">{img(r, "two-leaves-bud", "Two leaves and a bud, freshly picked in Sri Lanka")}</div>
<div class="fresh-text"><p class="label">Why it tastes fresh</p><h2>Grown, picked and packed in Sri Lanka.</h2>
<ul class="points">
<li><b>Packed at source</b><span>Sealed fresh in Sri Lanka, not blended and repacked abroad.</span></li>
<li><b>Lion Logo</b><span>Certified 100% pure Ceylon tea.</span></li>
<li><b>Every cup gives back</b><span>A share supports tea communities and conservation.</span></li></ul>
<a class="link" href="our-story.html">Read our story →</a></div>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><h2>Brew it right.</h2><a class="link" href="tea-moments/brewing-guide.html">Brewing guide &amp; timer →</a></div>
<div class="brewrow">
<div class="bc"><span class="label">Black tea</span><b>100°C</b><span>3–5 minutes</span></div>
<div class="bc"><span class="label">Green tea</span><b>70–80°C</b><span>2–3 minutes</span></div>
<div class="bc"><span class="label">Herbal</span><b>100°C</b><span>3–5 minutes</span></div>
</div></div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>Tea moments.</h2><a class="link" href="tea-moments/index.html">All stories →</a></div>
<div class="rail">
<a class="story" href="tea-moments/recipes.html">{img(r, "blog-ginger", "")}<span class="label">Recipes</span><h3>3 family tea recipes for rainy evenings</h3></a>
<a class="story" href="tea-moments/brewing-guide.html">{img(r, "blog-brewing", "")}<span class="label">Brewing</span><h3>How to brew the perfect cup</h3></a>
<a class="story" href="tea-moments/green-tea-benefits.html">{img(r, "blog-iced", "")}<span class="label">Wellness</span><h3>Green tea benefits: what the research says</h3></a>
</div></div></section>
""", "Home")

# ================================================================ TEAS OVERVIEW
page("teas.html", "Our Teas – Everyday, Exceptional & Green Tea | Dilmah",
 "All Dilmah teas in one place: the Everyday Family Pack, the Exceptional Relax & Gift collection and natural Ceylon green tea.",
f"""<section class="sec top"><div class="wrap">
<p class="label">Our teas</p><h1 class="pt">Three teas. Pick your moment.</h1>
<div class="teagrid">{''.join(f'''<a class="tc t-{k}" href="{t["href"]}"><div class="tc-pack">{pack(r, k)}</div>
<div class="tc-body"><span class="label">{t["moment"]}</span><h2>{t["name"]}</h2><p>{t["line"]}</p><span class="link">Explore →</span></div></a>''' for k, t in TEAS.items())}</div>
</div></section>""", "Teas")

# ================================================================ PRODUCT PAGES
def product(path, key, title, desc, extra):
    r = "../"; t = TEAS[key]
    others = "".join(f'<a class="oc t-{k}" href="../{o["href"]}">{pack(r, k, "sm")}<span><b>{o["name"]}</b><small>{o["moment"]}</small></span></a>' for k, o in TEAS.items() if k != key)
    page(path, title, desc, f"""
<section class="prod t-{key}"><div class="wrap prod-in">
<div class="prod-stage">{pack(r, key, "lg")}</div>
<div class="prod-info">
<p class="crumbs"><a href="../index.html">Home</a> / <a href="../teas.html">Teas</a></p>
<p class="label">{t["moment"]}</p><h1>{t["head"]}</h1><p class="lead">{t["line"]}</p>
<ul class="facts">{''.join(f'<li>{f}</li>' for f in t["facts"])}</ul>
<p class="cta"><a class="btn t-{key}" href="../where-to-buy.html">Find it near you →</a></p>
</div></div></section>
{extra}
<section class="sec"><div class="wrap"><h2 class="h-sm">Other teas</h2><div class="others">{others}</div></div></section>
""", "Teas")

product("shop/everyday.html", "everyday", "Dilmah Premium Ceylon Tea Family Pack – 100 Tea Bags",
 "Dilmah tea bags for the whole family: Premium Ceylon Tea, 100 tea bags of single-origin black tea. Where to buy near you in Sri Lanka.",
f"""<section class="sec"><div class="wrap moment">
<div class="moment-img">{img("../", "family-morning", "Family sharing morning tea")}</div>
<div><p class="label">The moment</p><h2>Made for families who start the day together.</h2>
<table class="tbl"><tr><th>Tea</th><td>Single-origin Ceylon black tea</td></tr><tr><th>Pack</th><td>100 tea bags</td></tr><tr><th>Taste</th><td>Bright, medium strength</td></tr><tr><th>Brew</th><td>100°C · 3–5 minutes</td></tr><tr><th>Origin</th><td>Grown and packed in Sri Lanka</td></tr></table>
<a class="link" href="../tea-moments/recipes.html">Family tea recipes →</a></div></div></section>""")

product("shop/exceptional.html", "exceptional", "Dilmah Exceptional Tea Gift Collection | Chamomile, Herbal & Gourmet Tea",
 "The Dilmah Exceptional collection: hand-picked gourmet teas and herbal infusions such as chamomile and jasmine green tea, in elegant gift boxes.",
f"""<section class="sec"><div class="wrap moment">
<div class="moment-img">{img("../", "evening-reset", "A calm evening cup of tea")}</div>
<div><p class="label">Inside the box</p><h2>Three teas for a slower evening.</h2>
<div class="chips" data-flavours>
<button aria-pressed="true" data-note="Floral and calming, a gentle green tea for the evening.">Jasmine Green</button>
<button aria-pressed="false" data-note="Soft, honeyed and naturally caffeine-free, ideal before sleep.">Chamomile</button>
<button aria-pressed="false" data-note="A rich gourmet black tea for a slow weekend cup.">Gourmet Black</button></div>
<p class="note-out" aria-live="polite">Floral and calming, a gentle green tea for the evening.</p>
<a class="link" href="../corporate-gifting.html">Gifting for teams →</a></div></div></section>""")

product("shop/green-wellness.html", "green", "Dilmah Ceylon Green Tea – 100% Natural, No Added Sugar",
 "Dilmah green tea in Sri Lanka: Pure, Jasmine, Lemongrass, Moroccan Mint and Ginger. All natural, no added sugar, grown and packed in Sri Lanka.",
f"""<section class="sec"><div class="wrap moment">
<div class="moment-img">{img("../", "healthy-routine", "Iced green tea on a sunny table")}</div>
<div><p class="label">Five flavours</p><h2>Just green tea. Nothing to hide.</h2>
<div class="chips" data-flavours>
<button aria-pressed="true" data-note="Ceylon green tea. Clean, gentle and bright.">Pure</button>
<button aria-pressed="false" data-note="Ceylon green tea and natural jasmine. Floral and calming.">Jasmine</button>
<button aria-pressed="false" data-note="Ceylon green tea and lemongrass. Fresh and citrusy.">Lemongrass</button>
<button aria-pressed="false" data-note="Ceylon green tea and spearmint. Cool and refreshing.">Moroccan Mint</button>
<button aria-pressed="false" data-note="Ceylon green tea and ginger. Warm with a gentle bite.">Ginger</button></div>
<p class="note-out" aria-live="polite">Ceylon green tea. Clean, gentle and bright.</p>
<a class="link" href="../tea-moments/green-tea-benefits.html">Green tea benefits →</a></div></div></section>""")

# ================================================================ STORY
r = ""
page("our-story.html", "Our Story – Dilmah Ceylon Tea Company | Garden to Cup",
 "The story of the Dilmah Ceylon tea company: founded in 1988 by Merrill J. Fernando to bring pure Ceylon tea from garden to cup, with a purpose beyond profit.",
header(r, "lineup", '<a href="index.html">Home</a> / Our Story', "Our story", "A family tea with a <em>purpose</em>.", "Founded in 1988 by Merrill J. Fernando, a third-generation tea taster, to bring Ceylon tea straight from the garden to your cup.") + f"""
<section class="sec"><div class="wrap moment">
<div class="moment-img">{img(r, "two-leaves-bud", "Two leaves and a bud held by a tea plucker")}</div>
<div class="prose"><p class="label">Garden to cup</p><h2>Handled by the people who grew it.</h2>
<p>For decades, Ceylon tea left Sri Lanka in bulk to be blended and packed abroad. Dilmah changed that: one family brand that grows, picks, tastes and packs its own tea in Sri Lanka.</p>
<p>Today it is enjoyed in more than 100 countries, and still packed at source.</p></div></div></section>
<section class="sec alt"><div class="wrap"><h2 class="h-sm">Every cup gives back</h2><div class="trio">
<div><b>MJF Charitable Foundation</b><p>Supports communities in the tea gardens and beyond.</p></div>
<div><b>Dilmah Conservation</b><p>Protects Sri Lanka's forests, wildlife and biodiversity.</p></div>
<div><b>Carbon neutral</b><p>The whole range is certified carbon neutral.</p></div></div></div></section>""", "Our Story")

# ================================================================ GIFTING
page("corporate-gifting.html", "Corporate Tea Gifts in Sri Lanka | Dilmah",
 "Corporate gifts in Sri Lanka from Dilmah: Exceptional tea gift boxes for staff, clients and events, with custom notes.",
header(r, "corporate-gifts", '<a href="index.html">Home</a> / Gifting', "Corporate gifting", "Gifts that say <em>you care.</em>", "Healthy, elegant tea gifts for staff, clients and the festive season.") + """
<section class="sec"><div class="wrap"><div class="trio steps">
<div><span class="n">1</span><b>Tell us the occasion</b><p>Number of gifts, date and event.</p></div>
<div><span class="n">2</span><b>Choose box and note</b><p>Exceptional, Green Tea or a mix, with your message.</p></div>
<div><span class="n">3</span><b>Approve and relax</b><p>Delivered island-wide, ready to hand out.</p></div></div>
<p class="cta center"><a class="btn t-exceptional" href="contact.html">Start a gifting enquiry →</a></p></div></section>""", "Gifting")

# ================================================================ TEA MOMENTS
r = "../"
def card(r, slot, tag, title, href):
    return f'<a class="story" href="{href}">{img(r, slot, "")}<span class="label">{tag}</span><h3>{title}</h3></a>'
page("tea-moments/index.html", "Tea Moments – Brewing Guides, Recipes & Wellness | Dilmah",
 "Tea Moments by Dilmah: how to brew Ceylon tea, family tea recipes and green tea benefits.",
f"""<section class="sec top"><div class="wrap"><p class="label">Tea Moments</p><h1 class="pt">Get more from every cup.</h1>
<div class="rail grid">{card(r, "blog-brewing", "Brewing · 3 min", "How to brew the perfect cup of Ceylon tea", "brewing-guide.html")}
{card(r, "blog-ginger", "Recipes · 4 min", "3 family tea recipes for rainy evenings", "recipes.html")}
{card(r, "two-leaves-bud", "Wellness · 5 min", "Green tea benefits: what the research says", "green-tea-benefits.html")}</div></div></section>""", "Moments")

page("tea-moments/brewing-guide.html", "How to Brew the Perfect Cup of Ceylon Tea | Dilmah Tea Moments",
 "How to brew Dilmah tea: water temperatures and steeping times for black tea, green tea and herbal infusions, with a brew timer.",
f"""<section class="sec top"><div class="wrap brew" data-brew>
<div><p class="crumbs"><a href="../index.html">Home</a> / <a href="index.html">Tea Moments</a></p><p class="label">Brewing guide</p><h1 class="pt">How to brew the perfect cup.</h1>
<p class="lead">Pick your tea and start the timer. We'll tell you when it's ready.</p>
<div class="chips" role="group" aria-label="Tea type">
<button aria-pressed="true" data-secs="240" data-temp="100°C">Black</button>
<button aria-pressed="false" data-secs="150" data-temp="70–80°C">Green</button>
<button aria-pressed="false" data-secs="240" data-temp="100°C">Herbal</button>
<button aria-pressed="false" data-secs="300" data-temp="100°C">Milk tea</button></div>
<p class="water">Water <b data-temp>100°C</b></p>
<button class="btn" data-start>Start timer</button></div>
<div class="ring"><svg viewBox="0 0 260 260" aria-hidden="true"><circle class="bgc" cx="130" cy="130" r="120"/><circle class="fg" cx="130" cy="130" r="120"/></svg><b data-time>4:00</b></div>
</div></section>
<section class="sec alt"><div class="wrap prose"><table class="tbl"><tr><th>Tea</th><th>Water</th><th>Steep</th></tr><tr><td>Black tea</td><td>95–100°C</td><td>3–5 min</td></tr><tr><td>Green tea</td><td>70–80°C</td><td>2–3 min</td></tr><tr><td>Oolong</td><td>80–90°C</td><td>2–3 min</td></tr><tr><td>Herbal infusions</td><td>95–100°C</td><td>3–5 min</td></tr></table>
<h2>Five steps to a better cup</h2><ol><li>Use fresh, cold water heated to the right temperature.</li><li>Warm the cup or pot first.</li><li>One tea bag per cup.</li><li>Time the steep: longer is stronger, not better.</li><li>Taste before adding milk or sugar.</li></ol></div></section>""", "Moments")

page("tea-moments/recipes.html", "3 Family Tea Recipes – Ginger Tea, Milk Tea & Iced Tea | Dilmah",
 "Easy Ceylon tea recipes for the family: ginger plain tea, Ceylon milk tea and iced jasmine green tea.",
header(r, "blog-ginger", '<a href="../index.html">Home</a> / <a href="index.html">Tea Moments</a>', "Recipes", "3 family tea recipes for rainy evenings.", "Simple recipes made with everyday Dilmah tea.") + """
<section class="sec"><div class="wrap trio recipes">
<div><span class="label">Serves 4</span><b>Ginger plain tea</b><ol><li>Boil 4 cups of water with crushed ginger.</li><li>Add 4 Family Pack tea bags; steep 4 min.</li><li>Serve with jaggery.</li></ol></div>
<div><span class="label">Serves 4</span><b>Ceylon milk tea</b><ol><li>Brew 4 tea bags in 2 cups of boiling water, 5 min.</li><li>Add 2 cups of hot milk.</li><li>Sweeten and pour from a height.</li></ol></div>
<div><span class="label">Serves 2</span><b>Iced jasmine green tea</b><ol><li>Steep 2 jasmine green tea bags in 80°C water, 3 min.</li><li>Cool and pour over ice.</li><li>Add lime and mint.</li></ol></div>
</div></section>""", "Moments")

page("tea-moments/green-tea-benefits.html", "Green Tea Benefits: What the Research Says | Dilmah",
 "Green tea benefits explained: what green tea contains, what drinking green tea can and cannot do, and how to choose a natural Ceylon green tea.",
header(r, "two-leaves-bud", '<a href="../index.html">Home</a> / <a href="index.html">Tea Moments</a>', "Wellness", "Green tea benefits: what the research says.", "A plain-language look at green tea, and what to check on the pack.") + """
<section class="sec"><div class="wrap prose">
<h2>What is in green tea?</h2><p>Green tea comes from the same plant as black tea, but the leaves are heated soon after picking instead of being oxidised. This keeps more of the plant compounds called catechins and gives a lighter, fresher taste. It has less caffeine than coffee.</p>
<h2>What can it do?</h2><p>Unsweetened green tea is an easy way to drink more fluids without sugar. Green tea is a drink, not a medicine: it works best as part of a balanced diet and active lifestyle. Speak to a doctor before using any tea for a health condition.</p>
<h2>How to choose a good green tea</h2><ul><li><b>Read the ingredients:</b> tea and natural ingredients only, no added sugar.</li><li><b>Check the origin:</b> where it was grown and packed.</li><li><b>Brew it right:</b> 70–80°C for 2–3 minutes avoids bitterness.</li></ul>
<p><a class="btn t-green" href="../shop/green-wellness.html">Explore Green Tea →</a></p></div></section>""", "Moments")

# ================================================================ BUY + CONTACT
r = ""
page("where-to-buy.html", "Where to Buy Dilmah Tea Near You | Sri Lanka",
 "Where to buy Dilmah tea near you: leading supermarkets, local shops and online grocery in Sri Lanka.",
"""<section class="sec top"><div class="wrap"><p class="label">Where to buy</p><h1 class="pt">Find Dilmah near you.</h1>
<div class="trio">
<div><b>Supermarkets</b><p>Keells, Cargills Food City, Arpico Super Centre and Glomark.</p></div>
<div><b>Neighbourhood shops</b><p>Ask for the Everyday Family Pack at your local grocery.</p></div>
<div><b>Online grocery</b><p>Order through supermarket apps and online grocery services.</p></div></div>
<p class="note">Concept site: a store-locator map would sit here. Availability varies by outlet.</p></div></section>""", "Buy")

page("contact.html", "Contact | Dilmah Rebrand Concept", "Contact page for the Dilmah rebrand concept website.",
"""<section class="sec top"><div class="wrap moment">
<div class="prose"><p class="label">Contact</p><h1 class="pt">We'd love to hear from you.</h1><p>The full site would offer WhatsApp, Messenger, phone and email. This is a student concept, so no real contact details are listed.</p></div>
<form class="form" data-demo><p class="note">Demo form. It does not send or store anything.</p>
<label>Enquiry<select><option>Product question</option><option>Corporate gifting</option><option>Feedback</option></select></label>
<label>Message<textarea rows="4"></textarea></label><button class="btn" type="submit">Send (demo)</button></form></div></section>""", None)

open(".nojekyll", "w").close()
os.makedirs("assets/img/gemini", exist_ok=True)
open("assets/img/gemini/README.md", "w").write(
"# Gemini images\n\nUpload Gemini images here as .jpg with these exact names; the site uses them automatically. "
"Until a file exists, the page shows a free fallback photo.\n\n" + "\n".join(f"- `{k}.jpg`" for k in SLOTS) + "\n")
open("README.md", "w").write("# Dilmah – rebrand concept website\n\nAcademic concept site for the SLIM DDM I 2026 Part II assignment. "
"Unofficial; not affiliated with or endorsed by Dilmah Ceylon Tea Company PLC. Nothing is sold here.\n\n"
"Separate desktop (>= 900px) and mobile (< 900px) designs. Regenerate with `python build.py`.\n\n" + CREDITS + "\n")
print("built")
