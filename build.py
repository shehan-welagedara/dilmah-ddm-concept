"""Generates the Dilmah DDM concept website (static HTML) into this folder."""
import os

U = "https://images.unsplash.com/"
P = {  # Unsplash photos (hotlinked, credited in footer)
    "plantation": U + "photo-1544015759-237f87d55ef3?auto=format&fit=crop&w=1800&q=70",
    "valley": U + "photo-1596371570325-95602c930e6e?auto=format&fit=crop&w=1600&q=70",
    "family": U + "photo-1627876680184-8321955799af?auto=format&fit=crop&w=1200&q=70",
    "green": U + "photo-1627435601361-ec25f5b1d0e5?auto=format&fit=crop&w=1200&q=70",
    "cups": U + "photo-1647330503232-77fc20c12375?auto=format&fit=crop&w=1200&q=70",
    "giftbox": U + "photo-1593522427820-c35045888f11?auto=format&fit=crop&w=1200&q=70",
    "teaset": U + "photo-1518881922778-bacb4debc3d7?auto=format&fit=crop&w=1200&q=70",
    "leaves": U + "photo-1567922045116-2a00fae2ed03?auto=format&fit=crop&w=1200&q=70",
}
CREDITS = ("Photos from Unsplash by Jerry Kavan, Steffen Bertram, Maddi Bazzocco, Laårk Boshoff, "
           "Jhunelle Francis Sardido, Customerbox, Sixteen Miles Out and Aniketh Kanukurthi.")

NAV = [
    ("index.html", "Home", []),
    ("our-story.html", "Our Story", [("our-story.html#garden-to-cup", "Garden to Cup"), ("our-story.html#purpose", "A Purpose Beyond Profit")]),
    ("shop/index.html", "Shop", [("shop/everyday-teas.html", "Everyday Teas – Family Pack"), ("shop/exceptional-gifts.html", "Exceptional & Gifts"), ("shop/green-tea-wellness.html", "Green Tea & Wellness")]),
    ("corporate-gifting.html", "Corporate Gifting", []),
    ("tea-moments/index.html", "Tea Moments", [("tea-moments/brewing-guide.html", "Brewing Guide"), ("tea-moments/recipes.html", "Recipes"), ("tea-moments/green-tea-benefits.html", "Wellness: Green Tea Benefits")]),
    ("where-to-buy.html", "Where to Buy", []),
    ("contact.html", "Contact", []),
]

def page(path, title, desc, body, section=None):
    depth = path.count("/")
    r = "../" * depth
    items = []
    for href, label, sub in NAV:
        on = ' class="on"' if section == label else ""
        subhtml = ""
        if sub:
            subhtml = '<ul class="sub">' + "".join(f'<li><a href="{r}{h}">{l}</a></li>' for h, l in sub) + "</ul>"
        items.append(f'<li><a href="{r}{href}"{on}>{label}{" ▾" if sub else ""}</a>{subhtml}</li>')
    html = f"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<script>document.documentElement.className="js"</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=EB+Garamond:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/style.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🍵</text></svg>">
</head>
<body>
<div class="notice">Academic concept website for the SLIM Diploma in Digital Marketing (DDM I 2026) – a student project, not affiliated with or endorsed by Dilmah Ceylon Tea Company PLC. Nothing is sold here.</div>
<header class="site"><div class="wrap nav">
<a class="logo" href="{r}index.html">Dilmah<small>PURE CEYLON TEA · CONCEPT</small></a>
<button class="burger" aria-label="Open menu" onclick="document.querySelector('nav.menu').classList.toggle('open')">☰</button>
<nav class="menu" aria-label="Main"><ul>{''.join(items)}</ul></nav>
<div class="lang"><b>EN</b> | සිංහල</div>
</div></header>
<main>
{body}
</main>
<footer class="site"><div class="wrap">
<div class="cols">
<div><div class="flogo">Dilmah</div><p style="margin-top:10px">A purpose beyond profit. When you choose Dilmah, you choose a tea that cares – for the people who grew it and the land that nurtured it.</p>
<div class="social"><a href="#" aria-label="Facebook">f</a><a href="#" aria-label="Instagram">IG</a><a href="#" aria-label="TikTok">TT</a><a href="#" aria-label="YouTube">YT</a></div></div>
<div><h4>Shop</h4><ul><li><a href="{r}shop/everyday-teas.html">Everyday Teas</a></li><li><a href="{r}shop/exceptional-gifts.html">Exceptional &amp; Gifts</a></li><li><a href="{r}shop/green-tea-wellness.html">Green Tea &amp; Wellness</a></li></ul></div>
<div><h4>Our Story</h4><ul><li><a href="{r}our-story.html#garden-to-cup">Garden to Cup</a></li><li><a href="{r}our-story.html#purpose">Purpose Beyond Profit</a></li><li><a href="{r}tea-moments/index.html">Tea Moments</a></li></ul></div>
<div><h4>Help</h4><ul><li><a href="{r}where-to-buy.html">Where to Buy</a></li><li><a href="{r}corporate-gifting.html">Corporate Gifting</a></li><li><a href="{r}contact.html">Contact</a></li></ul></div>
</div>
<div class="legal">Concept site created by Shehan Welagedara for the SLIM DDM I 2026 Part II assignment (Digital Strategy Simulation). Dilmah is a trademark of its owner and is used here only for academic analysis. For real products and information, visit the official Dilmah website. {CREDITS}</div>
</div></footer>
<script>
const io=new IntersectionObserver(e=>e.forEach(x=>{{if(x.isIntersecting){{x.target.classList.add('in');io.unobserve(x.target)}}}}),{{threshold:.12}});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
</script>
</body>
</html>
"""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(html)

def hero_page(r, eyebrow, h1, text, img, crumbs=""):
    return f'<section class="page-hero" style="background-image:url({img})"><div class="wrap">{crumbs}<p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p>{text}</p></div></section>'

# ---------------- HOME ----------------
page("index.html", "Dilmah Tea – Pure Ceylon Tea, Garden to Cup | Sri Lanka",
 "Dilmah tea: pure, single-origin Ceylon tea grown, picked and packed in Sri Lanka. Everyday family packs, Exceptional gifts and natural green tea.",
f"""
<section class="hero" style="background-image:url({P['plantation']})"><div class="wrap">
<p class="eyebrow">Since 1988 · Sri Lanka</p>
<h1>Pure Ceylon tea, from our garden to your cup.</h1>
<p class="lead">Single-origin Ceylon tea, packed fresh at source in Sri Lanka – with a purpose beyond profit.</p>
<div class="actions"><a class="btn gold" href="shop/index.html">Explore our teas</a><a class="btn ghost" href="our-story.html">Our story</a></div>
</div></section>

<section class="block"><div class="wrap center">
<p class="eyebrow">Find your cup</p><h2>Three ranges for three moments of your day</h2>
<p class="sub">Whether it is the first cup with the family, a quiet reset after work or a healthier daily habit, there is a Dilmah for that moment.</p>
<div class="grid3" style="text-align:left">
<article class="card reveal"><div class="img" style="background-image:url({P['family']})"></div><div class="body"><span class="tag">Everyday · for the family</span><h3>Premium Ceylon Tea Family Pack</h3><p>100 cups of the same trusted taste. Great value for the whole family.</p><a class="btn" href="shop/everyday-teas.html">See the Family Pack</a></div></article>
<article class="card reveal"><div class="img" style="background-image:url({P['cups']})"></div><div class="body"><span class="tag">Unwind &amp; gift</span><h3>Exceptional Collection</h3><p>Hand-picked teas and infusions for your evening reset – and the perfect gift.</p><a class="btn" href="shop/exceptional-gifts.html">Explore gifts</a></div></article>
<article class="card reveal"><div class="img" style="background-image:url({P['green']})"></div><div class="body"><span class="tag">Natural wellness</span><h3>Ceylon Green Tea Range</h3><p>Pure, Jasmine, Lemongrass, Moroccan Mint and Ginger – 100% natural, nothing added.</p><a class="btn" href="shop/green-tea-wellness.html">Discover green tea</a></div></article>
</div></div></section>

<section class="stats"><div class="wrap grid4">
<div class="reveal"><b>1988</b><span>Founded by Merrill J. Fernando</span></div>
<div class="reveal"><b>100+</b><span>Countries enjoy Dilmah</span></div>
<div class="reveal"><b>100%</b><span>Ceylon tea, packed at source</span></div>
<div class="reveal"><b>Carbon</b><span>neutral range</span></div>
</div></section>

<section class="block"><div class="wrap grid2">
<img class="rounded reveal" src="{P['valley']}" alt="Tea gardens in Sri Lanka's hill country">
<div class="reveal"><p class="eyebrow">Garden to cup</p><h2>Grown, picked and packed in Sri Lanka</h2>
<p style="margin:16px 0 24px;color:var(--soft)">Dilmah was founded to bring authentic Ceylon tea straight from the gardens to your cup, without middlemen. Every pack carries the Lion Logo, the mark of 100% pure Ceylon tea packed in Sri Lanka.</p>
<a class="btn line" href="our-story.html#garden-to-cup">How it gets to your cup</a></div>
</div></section>

<section class="block" style="padding-top:0"><div class="wrap"><div class="band green reveal">
<div><p class="eyebrow">Gifting season</p><h2>Celebrations are coming. Gift something meaningful.</h2><p style="margin-top:10px">Corporate and bulk gift orders with custom notes – delivered island-wide.</p></div>
<a class="btn gold" href="corporate-gifting.html">Plan a corporate gift →</a></div></div></section>

<section class="block sand"><div class="wrap center">
<p class="eyebrow">Tea Moments</p><h2>Brewing guides, recipes and wellness reads</h2><p class="sub">Simple ideas to get more from every cup.</p>
<div class="grid3" style="text-align:left">
<article class="card reveal"><div class="img" style="background-image:url({P['leaves']})"></div><div class="body"><span class="tag">Wellness · 5 min read</span><h3>Green tea benefits: what the research says</h3><a class="btn line" href="tea-moments/green-tea-benefits.html">Read</a></div></article>
<article class="card reveal"><div class="img" style="background-image:url({P['teaset']})"></div><div class="body"><span class="tag">Brewing guide · 3 min</span><h3>How to brew the perfect cup of Ceylon tea</h3><a class="btn line" href="tea-moments/brewing-guide.html">Read</a></div></article>
<article class="card reveal"><div class="img" style="background-image:url({P['family']})"></div><div class="body"><span class="tag">Recipes · 4 min</span><h3>3 family tea recipes for rainy evenings</h3><a class="btn line" href="tea-moments/recipes.html">Read</a></div></article>
</div></div></section>

<section class="block"><div class="wrap center">
<p class="eyebrow">Follow us</p><h2>From our social pages</h2><p class="sub">Family moments, unwind rituals and stories from the tea gardens.</p>
<div class="posts">
<img class="reveal" src="assets/img/f1.jpg" alt="Facebook post: 100 cups of the same trusted taste">
<img class="reveal" src="assets/img/i1.jpg" alt="Instagram post: gifts that say you care">
<img class="reveal" src="assets/img/i3.jpg" alt="Instagram post: 4 flavours, 0 sugar, 100% natural">
<img class="reveal" src="assets/img/i4.jpg" alt="Instagram post: grown, picked and packed in Sri Lanka">
</div></div></section>
""", "Home")

# ---------------- OUR STORY ----------------
page("our-story.html", "Our Story – Dilmah Ceylon Tea Company | Garden to Cup",
 "The story of the Dilmah Ceylon tea company: founded in 1988 by Merrill J. Fernando to bring pure Ceylon tea from garden to cup, with a purpose beyond profit.",
hero_page("", "Our story", "A family tea, with a purpose beyond profit", "Founded in 1988 by Merrill J. Fernando, a third-generation tea taster, to bring authentic Ceylon tea straight from the gardens to the people who drink it.", P['valley']) + f"""
<section class="block" id="garden-to-cup"><div class="wrap grid2">
<div class="prose reveal"><p class="eyebrow">Garden to cup</p><h2>Pure Ceylon tea, handled by the people who grew it</h2>
<p>For decades, Ceylon tea left Sri Lanka in bulk and was blended and packed abroad. Merrill J. Fernando started Dilmah to change that: one family brand that grows, picks, tastes and packs its own tea in Sri Lanka.</p>
<ol class="steps"><li><b>Grown</b> in Sri Lanka's tea gardens, from the hill country to the lowlands.</li><li><b>Hand-picked</b> two leaves and a bud at a time.</li><li><b>Tasted</b> and selected by tea tasters for quality and character.</li><li><b>Packed at source</b> in Peliyagoda, so the tea reaches you fresh, carrying the Lion Logo of pure Ceylon tea.</li></ol>
</div>
<img class="rounded reveal" src="{P['plantation']}" alt="Tea plantation in Sri Lanka">
</div></section>
<section class="block sand" id="purpose"><div class="wrap">
<div class="center"><p class="eyebrow">A purpose beyond profit</p><h2>Every cup gives back</h2><p class="sub">“When you choose Dilmah, you choose a tea that cares. You support the people who grew it and the land that nurtured it.”</p></div>
<div class="grid3">
<div class="feature reveal"><div class="ic">🤝</div><div><h3>MJF Charitable Foundation</h3><p>A share of Dilmah's earnings supports communities in the tea gardens and beyond.</p></div></div>
<div class="feature reveal"><div class="ic">🌿</div><div><h3>Dilmah Conservation</h3><p>Programmes that protect Sri Lanka's forests, wildlife and biodiversity.</p></div></div>
<div class="feature reveal"><div class="ic">🌍</div><div><h3>Carbon neutral range</h3><p>Dilmah's whole range is certified carbon neutral.</p></div></div>
</div></div></section>
""", "Our Story")

# ---------------- SHOP INDEX ----------------
page("shop/index.html", "Shop Dilmah Teas – Everyday, Exceptional & Green Tea | Sri Lanka",
 "Browse Dilmah tea ranges: Premium Ceylon Tea family packs, the Exceptional gift collection and the all-natural Ceylon green tea range.",
hero_page("../", "Shop", "Our teas", "Three ranges, each made for a different moment. Concept site: products are shown for illustration and are not sold here.", P['teaset'], '<p class="crumbs"><a href="../index.html">Home</a> / Shop</p>') + f"""
<section class="block"><div class="wrap grid3">
<article class="card reveal"><div class="img" style="background-image:url({P['family']})"></div><div class="body"><span class="tag">P1 · Everyday</span><h3>Premium Ceylon Tea Family Pack</h3><p>Single-origin Ceylon black tea, 100 tea bags, medium strength for everyday drinking.</p><a class="btn" href="everyday-teas.html">View</a></div></article>
<article class="card reveal"><div class="img" style="background-image:url({P['cups']})"></div><div class="body"><span class="tag">P2 · Unwind &amp; gift</span><h3>Exceptional Relaxation &amp; Gift Collection</h3><p>Hand-picked gourmet teas and infusions in gift boxes and tins.</p><a class="btn" href="exceptional-gifts.html">View</a></div></article>
<article class="card reveal"><div class="img" style="background-image:url({P['green']})"></div><div class="body"><span class="tag">P3 · Natural wellness</span><h3>Ceylon Green Tea &amp; Wellness</h3><p>All-natural green teas in five flavours, with no added sugar.</p><a class="btn" href="green-tea-wellness.html">View</a></div></article>
</div></section>""", "Shop")

# ---------------- P1 ----------------
page("shop/everyday-teas.html", "Dilmah Premium Ceylon Tea Family Pack – 100 Tea Bags",
 "Dilmah tea bags for the whole family: Premium Ceylon Tea, 100 tea bags of single-origin black tea. See where to buy Dilmah tea near you in Sri Lanka.",
hero_page("../", "Everyday teas · for the family", "100 cups of the same trusted taste", "Dilmah Premium Ceylon Tea – single-origin Ceylon black tea in a family pack of 100 tea bags.", P['family'], '<p class="crumbs"><a href="../index.html">Home</a> / <a href="index.html">Shop</a> / Everyday Teas</p>') + f"""
<section class="block"><div class="wrap grid2">
<div class="prose reveal"><h2>අපේ උදේ පටන් ගන්නේ Dilmah එක්ක</h2><p>Every morning starts with tea. The Family Pack gives your household 100 cups of bright, medium-strength Ceylon tea from Sri Lanka's central highlands – the same reliable taste, cup after cup, at everyday value.</p>
<table class="spec"><tr><th colspan="2">At a glance</th></tr><tr><td>Tea</td><td>Single-origin Ceylon black tea</td></tr><tr><td>Pack</td><td>100 tea bags (family pack)</td></tr><tr><td>Strength</td><td>Medium, bright – great plain or with milk</td></tr><tr><td>Brew</td><td>Boiling water, 3–5 minutes</td></tr><tr><td>Origin</td><td>Grown and packed in Sri Lanka</td></tr></table>
<p style="margin-top:24px"><a class="btn" href="../where-to-buy.html">Find it near you</a> &nbsp; <a class="btn line" href="../tea-moments/recipes.html">Family recipes</a></p></div>
<img class="reveal" style="border-radius:20px" src="../assets/img/f1.jpg" alt="Dilmah Family Pack social post">
</div></section>
<section class="block sand"><div class="wrap grid3">
<div class="feature reveal"><div class="ic">👨‍👩‍👧</div><div><h3>Made for families</h3><p>A large pack means fewer trips to the shop and more cups for everyone.</p></div></div>
<div class="feature reveal"><div class="ic">🦁</div><div><h3>Lion Logo quality</h3><p>100% pure Ceylon tea packed in Sri Lanka.</p></div></div>
<div class="feature reveal"><div class="ic">🏪</div><div><h3>Easy to find</h3><p>On the shelf at leading supermarkets and local shops island-wide.</p></div></div>
</div></section>""", "Shop")

# ---------------- P2 ----------------
page("shop/exceptional-gifts.html", "Dilmah Exceptional Tea Gift Collection | Chamomile, Herbal & Gourmet Tea",
 "The Dilmah Exceptional collection: hand-picked gourmet teas and herbal infusions such as chamomile and jasmine green tea, in elegant gift boxes.",
hero_page("../", "Unwind &amp; gift", "Your five-minute reset after a long day", "The Dilmah Exceptional collection: hand-picked teas and herbal infusions, selected for quality, fragrance and character.", P['cups'], '<p class="crumbs"><a href="../index.html">Home</a> / <a href="index.html">Shop</a> / Exceptional &amp; Gifts</p>') + f"""
<section class="block"><div class="wrap grid2">
<img class="reveal" style="border-radius:20px" src="../assets/img/i1.jpg" alt="Exceptional gift collection social post">
<div class="prose reveal"><h2>Calm in a cup, elegance in a box</h2><p>After hours on site or in back-to-back meetings, a cup of Natural Jasmine Green Tea or a chamomile infusion turns the end of the day into a ritual. Tagged tea bags keep it quick – boil, steep, breathe.</p>
<h3>Gift-ready</h3><p>Presented in gift boxes and tins, the collection makes a healthy, thoughtful gift for colleagues, clients and hosts.</p>
<div class="chips"><span class="chip">Natural Jasmine Green Tea</span><span class="chip">Chamomile infusions</span><span class="chip">Gourmet black teas</span><span class="chip">Gift boxes &amp; tins</span></div>
<p style="margin-top:24px"><a class="btn" href="../corporate-gifting.html">Order gifts for your team</a> &nbsp; <a class="btn line" href="../where-to-buy.html">Where to buy</a></p></div>
</div></section>""", "Shop")

# ---------------- P3 ----------------
page("shop/green-tea-wellness.html", "Dilmah Ceylon Green Tea – 100% Natural, No Added Sugar",
 "Dilmah green tea in Sri Lanka: Pure, Jasmine, Lemongrass, Moroccan Mint and Ginger. All natural, no added sugar, grown and packed in Sri Lanka.",
hero_page("../", "Natural wellness", "5 flavours. 0 sugar. 100% natural.", "Dilmah Ceylon Green Tea is grown, hand-plucked and packed in Sri Lanka, with nothing added.", P['green'], '<p class="crumbs"><a href="../index.html">Home</a> / <a href="index.html">Shop</a> / Green Tea &amp; Wellness</p>') + """
<section class="block"><div class="wrap">
<div class="center"><h2>Choose your flavour</h2><p class="sub">Every flavour uses Ceylon green tea and natural ingredients only.</p></div>
<div class="flavours">
<div class="flv reveal" style="background:#2E7D4F"><b>Pure Green Tea</b><span>Clean, gentle and bright</span></div>
<div class="flv reveal" style="background:#7B5EA7"><b>Jasmine</b><span>Floral and calming</span></div>
<div class="flv reveal" style="background:#8A9A2B"><b>Lemongrass</b><span>Fresh and citrusy</span></div>
<div class="flv reveal" style="background:#2A8C86"><b>Moroccan Mint</b><span>Cool and refreshing</span></div>
<div class="flv reveal" style="background:#C77D1A"><b>Ginger</b><span>Warm with a gentle bite</span></div>
</div></div></section>
<section class="block sand"><div class="wrap grid2">
<div class="prose reveal"><h2>Why choose Ceylon green tea?</h2>
<ul><li><b>Nothing added:</b> no added sugar, no artificial flavours.</li><li><b>Sri Lankan origin:</b> grown, hand-plucked and packed in Sri Lanka.</li><li><b>Easy to brew:</b> water at 70–80°C for 2–3 minutes.</li></ul>
<p><a class="btn" href="../where-to-buy.html">Where to buy</a> &nbsp; <a class="btn line" href="../tea-moments/green-tea-benefits.html">Read: green tea benefits</a></p></div>
<img class="reveal" style="border-radius:20px" src="../assets/img/i3.jpg" alt="Green tea range social post">
</div></section>""", "Shop")

# ---------------- CORPORATE ----------------
page("corporate-gifting.html", "Corporate Tea Gifts in Sri Lanka | Dilmah",
 "Corporate gifts in Sri Lanka from Dilmah: Exceptional tea gift boxes for staff, clients and events, with bulk orders and custom notes.",
hero_page("", "Corporate gifting", "Corporate gifts that say you care", "Healthy, elegant tea gifts for staff celebrations, client thank-yous, conferences and festive seasons.", P['giftbox'], '<p class="crumbs"><a href="index.html">Home</a> / Corporate Gifting</p>') + """
<section class="block"><div class="wrap">
<div class="grid3">
<div class="feature reveal"><div class="ic">🎁</div><div><h3>Curated boxes</h3><p>Choose from Exceptional teas and infusions, or mix in green tea for wellness-minded teams.</p></div></div>
<div class="feature reveal"><div class="ic">✍️</div><div><h3>Personal touch</h3><p>Add a custom message card for every recipient.</p></div></div>
<div class="feature reveal"><div class="ic">🚚</div><div><h3>Island-wide delivery</h3><p>Delivered to offices and event venues across Sri Lanka.</p></div></div>
</div>
<div class="prose" style="margin:56px auto 0"><h2>How it works</h2><ol class="steps"><li>Tell us the occasion, number of gifts and delivery date.</li><li>Pick your gift box and message.</li><li>Approve the quote and we deliver.</li></ol>
<p><a class="btn" href="contact.html">Start a gifting enquiry</a></p></div>
</div></section>""", "Corporate Gifting")

# ---------------- TEA MOMENTS ----------------
page("tea-moments/index.html", "Tea Moments – Brewing Guides, Recipes & Wellness | Dilmah",
 "Tea Moments by Dilmah: how to brew Ceylon tea, family tea recipes and green tea benefits.",
hero_page("../", "Tea Moments", "Get more from every cup", "Brewing guides, recipes and wellness reads.", P['teaset'], '<p class="crumbs"><a href="../index.html">Home</a> / Tea Moments</p>') + f"""
<section class="block"><div class="wrap grid3">
<article class="card reveal"><div class="img" style="background-image:url({P['leaves']})"></div><div class="body"><span class="tag">Wellness</span><h3>Green tea benefits: what the research says</h3><a class="btn line" href="green-tea-benefits.html">Read</a></div></article>
<article class="card reveal"><div class="img" style="background-image:url({P['teaset']})"></div><div class="body"><span class="tag">Brewing guide</span><h3>How to brew the perfect cup of Ceylon tea</h3><a class="btn line" href="brewing-guide.html">Read</a></div></article>
<article class="card reveal"><div class="img" style="background-image:url({P['family']})"></div><div class="body"><span class="tag">Recipes</span><h3>3 family tea recipes for rainy evenings</h3><a class="btn line" href="recipes.html">Read</a></div></article>
</div></section>""", "Tea Moments")

page("tea-moments/brewing-guide.html", "How to Brew the Perfect Cup of Ceylon Tea | Dilmah Tea Moments",
 "How to brew Dilmah tea: water temperatures and steeping times for black tea, green tea and herbal infusions.",
hero_page("../", "Brewing guide", "How to brew the perfect cup of Ceylon tea", "Small changes in water temperature and time make a big difference.", P['teaset'], '<p class="crumbs"><a href="../index.html">Home</a> / <a href="index.html">Tea Moments</a> / Brewing Guide</p>') + """
<section class="block"><div class="wrap prose">
<h2>Temperature and time</h2>
<table class="spec"><tr><th>Tea</th><th>Water</th><th>Steep</th></tr><tr><td>Black tea</td><td>95–100°C</td><td>3–5 minutes</td></tr><tr><td>Green tea</td><td>70–80°C</td><td>2–3 minutes</td></tr><tr><td>Oolong tea</td><td>80–90°C</td><td>2–3 minutes</td></tr><tr><td>Herbal infusions</td><td>95–100°C</td><td>3–5 minutes</td></tr></table>
<p style="font-size:.85rem;margin-top:8px">Guide based on Dilmah's published brewing recommendations.</p>
<h2>Five steps to a better cup</h2>
<ol class="steps"><li>Use fresh, cold water and bring it to the right temperature.</li><li>Warm the cup or pot first.</li><li>Use one tea bag per cup.</li><li>Time the steep – longer is stronger, not better.</li><li>Add milk or sugar only after tasting.</li></ol>
</div></section>""", "Tea Moments")

page("tea-moments/recipes.html", "3 Family Tea Recipes – Ceylon Chai, Ginger Tea & Iced Tea | Dilmah",
 "Easy Ceylon tea recipes for the family: ginger plain tea, Ceylon milk tea and iced jasmine green tea.",
hero_page("../", "Recipes", "3 family tea recipes for rainy evenings", "Simple recipes made with everyday Dilmah tea.", P['family'], '<p class="crumbs"><a href="../index.html">Home</a> / <a href="index.html">Tea Moments</a> / Recipes</p>') + """
<section class="block"><div class="wrap grid3">
<div class="card reveal"><div class="body"><span class="tag">Serves 4</span><h3>Ginger plain tea</h3><ol><li>Boil 4 cups of water with a thumb of crushed ginger.</li><li>Add 4 Dilmah Premium tea bags; steep 4 minutes.</li><li>Serve with jaggery on the side.</li></ol></div></div>
<div class="card reveal"><div class="body"><span class="tag">Serves 4</span><h3>Ceylon milk tea</h3><ol><li>Brew 4 tea bags in 2 cups of boiling water for 5 minutes.</li><li>Add 2 cups of hot milk.</li><li>Sweeten to taste and pour from a height for froth.</li></ol></div></div>
<div class="card reveal"><div class="body"><span class="tag">Serves 2</span><h3>Iced jasmine green tea</h3><ol><li>Steep 2 jasmine green tea bags in 1 cup of 80°C water for 3 minutes.</li><li>Cool, then pour over ice.</li><li>Add lime and mint.</li></ol></div></div>
</div></section>""", "Tea Moments")

page("tea-moments/green-tea-benefits.html", "Green Tea Benefits: What the Research Says | Dilmah",
 "Green tea benefits explained: what green tea contains, what drinking green tea can and cannot do, and how to choose a natural Ceylon green tea.",
hero_page("../", "Wellness", "Green tea benefits: what the research says", "A plain-language look at drinking green tea – and what to check on the pack.", P['leaves'], '<p class="crumbs"><a href="../index.html">Home</a> / <a href="index.html">Tea Moments</a> / Green Tea Benefits</p>') + """
<section class="block"><div class="wrap prose">
<h2>What is in green tea?</h2>
<p>Green tea comes from the same plant as black tea, but the leaves are heated soon after picking instead of being oxidised. This keeps more of the plant compounds called catechins, and gives green tea its lighter colour and fresh taste. It also contains less caffeine than coffee.</p>
<h2>What can drinking green tea do?</h2>
<p>Unsweetened green tea is a simple way to drink more fluids without sugar. Researchers continue to study catechins, but green tea is a drink, not a medicine: it works best as part of a balanced diet and active lifestyle. Speak to a doctor before using any tea for a health condition.</p>
<h2>How to choose a good green tea</h2>
<ul><li><b>Read the ingredients:</b> look for tea and natural ingredients only, with no added sugar.</li><li><b>Check the origin:</b> know where it was grown and packed.</li><li><b>Brew it right:</b> 70–80°C water for 2–3 minutes avoids bitterness.</li></ul>
<p><a class="btn" href="../shop/green-tea-wellness.html">Explore the Ceylon Green Tea range</a></p>
</div></section>""", "Tea Moments")

# ---------------- WHERE TO BUY ----------------
page("where-to-buy.html", "Where to Buy Dilmah Tea Near You | Sri Lanka",
 "Where to buy Dilmah tea near you: leading supermarkets, local shops and online in Sri Lanka.",
hero_page("", "Where to buy", "Find Dilmah tea near you", "Dilmah teas are sold at supermarkets and local shops across Sri Lanka.", P['plantation'], '<p class="crumbs"><a href="index.html">Home</a> / Where to Buy</p>') + """
<section class="block"><div class="wrap">
<div class="stores">
<div class="store reveal"><h3>Supermarkets</h3><p>Keells, Cargills Food City, Arpico Super Centre and Glomark outlets island-wide.</p></div>
<div class="store reveal"><h3>Neighbourhood shops</h3><p>Ask for the Dilmah Premium Family Pack at your local grocery.</p></div>
<div class="store reveal"><h3>Online</h3><p>Order through supermarket apps and online grocery services.</p></div>
</div>
<p class="formnote" style="margin-top:32px">Concept site: the store locator map would sit here. Store availability varies – check with your local outlet.</p>
</div></section>""", "Where to Buy")

# ---------------- CONTACT ----------------
page("contact.html", "Contact | Dilmah Concept Site",
 "Contact page for the Dilmah DDM concept website.",
hero_page("", "Contact", "We'd love to hear from you", "Questions about our teas, gifting or tea moments.", P['teaset'], '<p class="crumbs"><a href="index.html">Home</a> / Contact</p>') + """
<section class="block"><div class="wrap grid2" style="align-items:start">
<div class="prose reveal"><h2>Ways to reach us</h2><p>In the full website, this page would offer WhatsApp, Facebook Messenger, phone and email, plus a corporate gifting form.</p><p>This is a student project, so no real contact details are listed. For anything about real Dilmah products, please use the official Dilmah website.</p></div>
<form class="demo reveal" onsubmit="event.preventDefault();this.querySelector('.formnote').textContent='Demo only: this concept form does not send or store anything.';">
<p class="formnote">Demo form for the assignment mock-up. It does not send or store any information.</p>
<label>Enquiry type<select><option>Product question</option><option>Corporate gifting</option><option>Feedback</option></select></label>
<label>Message<textarea rows="4" placeholder="Type a sample message"></textarea></label>
<button class="btn" type="submit">Send (demo)</button>
</form>
</div></section>""", "Contact")

open(".nojekyll", "w").close()
open("README.md", "w").write("# Dilmah – DDM concept website\n\nAcademic concept website built for the SLIM Diploma in Digital Marketing (DDM I 2026) Part II assignment, *Digital Strategy Simulation*. Not affiliated with or endorsed by Dilmah Ceylon Tea Company PLC. Nothing is sold through this site.\n\nStatic HTML/CSS, published with GitHub Pages. Regenerate pages with `python build.py`.\n\n" + CREDITS + "\n")
print("built")
