"""Builds the Dilmah rebrand concept website (static, GitHub Pages ready).

Images: every photo slot first loads assets/img/gemini/<slot>.jpg (your Gemini images);
if that file is missing it falls back to a free Unsplash photo. To swap in a Gemini image,
just upload it to assets/img/gemini/ with the slot name below – no rebuild needed.
"""
import os

U = "https://images.unsplash.com/"
SLOTS = {  # slot name -> fallback image (Unsplash, credited in footer) – matches the Gemini prompt guide
    "hero":            U + "photo-1544015759-237f87d55ef3?auto=format&fit=crop&w=2000&q=70",
    "lineup":          U + "photo-1596371570325-95602c930e6e?auto=format&fit=crop&w=1800&q=70",
    "two-leaves-bud":  U + "photo-1567922045116-2a00fae2ed03?auto=format&fit=crop&w=1200&q=70",
    "family-morning":  U + "photo-1627876680184-8321955799af?auto=format&fit=crop&w=1200&q=70",
    "evening-reset":   U + "photo-1647330503232-77fc20c12375?auto=format&fit=crop&w=1200&q=70",
    "healthy-routine": U + "photo-1627435601361-ec25f5b1d0e5?auto=format&fit=crop&w=1200&q=70",
    "pack-everyday":   "{r}assets/img/posts/E1.jpg",
    "pack-exceptional":"{r}assets/img/posts/X2.jpg",
    "pack-green":      "{r}assets/img/posts/G1.jpg",
    "corporate-gifts": U + "photo-1593522427820-c35045888f11?auto=format&fit=crop&w=1400&q=70",
    "blog-brewing":    U + "photo-1518881922778-bacb4debc3d7?auto=format&fit=crop&w=1200&q=70",
    "blog-ginger":     U + "photo-1627876680184-8321955799af?auto=format&fit=crop&w=1200&q=70",
    "blog-iced":       U + "photo-1627435601361-ec25f5b1d0e5?auto=format&fit=crop&w=1200&q=70",
}
CREDITS = ("Fallback photos from Unsplash by Jerry Kavan, Steffen Bertram, Maddi Bazzocco, Laårk Boshoff, "
           "Jhunelle Francis Sardido, Customerbox, Sixteen Miles Out and Aniketh Kanukurthi. "
           "Brand visuals created with Google Gemini where noted.")

def img(r, slot, alt, cls="", eager=False):
    fb = SLOTS[slot].replace("{r}", r)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="{r}assets/img/gemini/{slot}.jpg" alt="{alt}" {load} decoding="async" '
            f'onerror="this.onerror=null;this.src=\'{fb}\'">')

NAV = [("index.html", "Home"), ("our-story.html", "Our Story"), ("shop/everyday.html", "Everyday"),
       ("shop/exceptional.html", "Exceptional"), ("shop/green-wellness.html", "Green Wellness"),
       ("tea-moments/index.html", "Tea Moments"), ("corporate-gifting.html", "Gifting"), ("where-to-buy.html", "Where to Buy")]

def page(path, title, desc, body, current=None):
    r = "../" * path.count("/")
    links = "".join(f'<li><a href="{r}{h}"{" aria-current=page" if l == current else ""}>{l}</a></li>' for h, l in NAV)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#1E3B2C">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{r}assets/img/posts/B1.jpg">
<link rel="icon" href="{r}assets/img/dilmah-mark.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/fraunces-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css">
<script>document.documentElement.classList.add('js');try{{var t=localStorage.getItem('dilmah-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<script src="{r}assets/site.js" defer></script>
</head>
<body>
<div class="progress" aria-hidden="true"></div>
<div class="ribbon"><b>Rebrand concept</b> · SLIM Diploma in Digital Marketing student project · not affiliated with Dilmah Ceylon Tea Company PLC · nothing is sold here</div>
<header class="nav" role="banner">
<a class="brand" href="{r}index.html" aria-label="Dilmah concept home"><img class="std" src="{r}assets/img/dilmah-logo-primary.svg" alt="Dilmah"><img class="rev" src="{r}assets/img/dilmah-logo-primary-reverse.svg" alt="Dilmah"></a>
<nav aria-label="Main"><ul>{links}</ul></nav>
<button class="icon-btn" data-theme-toggle aria-label="Switch light or dark theme">☾</button>
<button class="icon-btn burger" aria-label="Open menu" aria-expanded="false">☰</button>
</header>
<main>
{body}
</main>
<footer>
<div class="wrap">
<p class="big">Pure Ceylon.<br><em>Purpose</em> in every cup.</p>
<div class="cols">
<div><img src="{r}assets/img/dilmah-logo-primary-reverse.svg" alt="Dilmah" style="height:46px"><p style="margin-top:16px;max-width:320px">A family tea, grown and packed in Sri Lanka since 1988, with a share of every cup going back to people and nature.</p>
<div class="socials"><a href="#" aria-label="Facebook">f</a><a href="#" aria-label="Instagram">IG</a><a href="#" aria-label="TikTok">TT</a><a href="#" aria-label="YouTube">YT</a></div></div>
<div><h4>Teas</h4><ul><li><a href="{r}shop/everyday.html">Everyday Family Pack</a></li><li><a href="{r}shop/exceptional.html">Exceptional &amp; Gifts</a></li><li><a href="{r}shop/green-wellness.html">Green Wellness</a></li></ul></div>
<div><h4>Discover</h4><ul><li><a href="{r}our-story.html">Our Story</a></li><li><a href="{r}tea-moments/index.html">Tea Moments</a></li><li><a href="{r}index.html#finder">Find my tea</a></li></ul></div>
<div><h4>Help</h4><ul><li><a href="{r}where-to-buy.html">Where to Buy</a></li><li><a href="{r}corporate-gifting.html">Corporate Gifting</a></li><li><a href="{r}contact.html">Contact</a></li></ul></div>
</div>
<p class="legal">Unofficial rebrand concept created by Shehan Welagedara for the SLIM DDM I 2026 Part II assignment (Digital Strategy Simulation). Dilmah is a trademark of Dilmah Ceylon Tea Company PLC, used here only for academic analysis; this site is not affiliated with or endorsed by the company. For real products, visit the official Dilmah website. {CREDITS}</p>
</div>
</footer>
<a class="btn saffron dock" href="{r}index.html#finder">✦ Find my tea</a>
</body>
</html>
"""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(html)

def phero(r, slot, crumbs, label, h1, lead, side=""):
    return f"""<section class="phero">{img(r, slot, "", "bg", True)}<div class="wrap"><div>
<p class="crumbs">{crumbs}</p><p class="label" style="color:var(--saffron)">{label}</p><h1 style="font-size:clamp(2.6rem,6vw,5rem)" data-split>{h1}</h1><p class="lead">{lead}</p></div>{side}</div></section>"""

# ---------------------------------------------------------------- HOME
r = ""
page("index.html", "Dilmah Tea – Pure Ceylon Tea, Garden to Cup | Sri Lanka",
 "Dilmah tea: pure, single-origin Ceylon tea grown, picked and packed in Sri Lanka. Everyday family packs, Exceptional gifts and natural green tea.",
f"""
<section class="hero">{img(r, "hero", "Sri Lankan hill-country tea plantation at sunrise", "bg", True)}
<div class="wrap">
<div><p class="label" style="color:var(--saffron)">Since 1988 · Sri Lanka</p>
<h1 data-split>Pure Ceylon. <em>Purpose</em> in every cup.</h1>
<p class="lead">Single-origin Ceylon tea, grown, picked and packed at source – with a share of every cup going back to the people and land behind it.</p>
<div class="cta"><a class="btn saffron" href="#finder">✦ Find my tea <span class="arr">→</span></a><a class="btn ghost" href="our-story.html">Our story</a></div></div>
<div class="hero-stats rv" style="--d:.6s"><div class="glass-card"><b>100%</b><span>Ceylon tea, packed at source</span></div><div class="glass-card"><b>100+</b><span>countries enjoy Dilmah</span></div><div class="glass-card" style="grid-column:span 2"><span>✦ The whole range is certified carbon neutral</span></div></div>
</div><a class="scroll-cue" href="#ranges" aria-label="Scroll down"></a></section>

<div class="marquee" aria-hidden="true"><div class="track">{''.join('<span>Pure Ceylon</span><span>Packed at source</span><span>Two leaves and a bud</span><span>Carbon neutral</span><span>Since 1988</span><span>A purpose beyond profit</span>' for _ in range(2))}</div></div>

<section id="ranges"><div class="wrap">
<div class="sec-head"><div><p class="label">Three ranges</p><h2 class="rv">One family. Three moments.</h2></div><p class="rv">Whether it's the first cup with your family, five quiet minutes after work, or a cleaner daily habit, there's a Dilmah for that moment.</p></div>
<div class="bento">
<a class="tile t-clay c3 r2 shade rv" href="shop/everyday.html">{img(r, "family-morning", "Family sharing morning tea", "ph")}<span class="chip">Everyday · Family Pack</span><div class="meta"><div><h3>100 cups of the same trusted taste.</h3><p style="opacity:.9;margin-top:8px">Premium Ceylon Tea · 100 tea bags</p></div><span class="arrow-btn">→</span></div></a>
<a class="tile t-plum c3 shade rv" style="--d:.1s" href="shop/exceptional.html">{img(r, "evening-reset", "A calm evening cup of tea", "ph")}<span class="chip">Exceptional</span><div class="meta"><h3>Your <em style="color:var(--gold)">five-minute</em> reset.</h3><span class="arrow-btn">→</span></div></a>
<a class="tile t-mint c3 rv" style="--d:.2s" href="shop/green-wellness.html"><span class="chip solid">Green Wellness</span><div class="meta"><div><h3>0 sugar. 100% natural.</h3><p style="margin-top:8px">Pure · Jasmine · Lemongrass · Mint · Ginger</p></div><span class="arrow-btn" style="background:var(--forest);color:#fff">→</span></div></a>
<div class="tile t-surface c2 rv"><span class="label">Packed at source</span><h3 style="color:var(--forest)">Fresh from Peliyagoda, not repacked abroad.</h3></div>
<div class="tile t-saffron c2 rv" style="--d:.1s"><span class="label" style="color:var(--ink)">Lion Logo</span><h3>100% pure Ceylon, certified.</h3></div>
<a class="tile t-forest c2 rv" style="--d:.2s" href="corporate-gifting.html"><span class="label" style="color:var(--saffron)">Gifting</span><div class="meta"><h3>Corporate gifts that say you care.</h3><span class="arrow-btn">→</span></div></a>
</div></div></section>

<section id="finder" style="padding-top:20px"><div class="wrap"><div class="finder rv" data-finder>
<div><p class="label" style="color:var(--saffron)">Tea finder · 30 seconds</p><h2>Which Dilmah is yours?</h2><p style="margin-top:16px;color:#DCE5DD;max-width:420px">Three quick questions and we'll match you with the range made for your moment. No sign-up, nothing saved.</p></div>
<div>
<div class="steps-dots"><i></i><i></i><i></i></div>
<div class="q"><h3>When do you most enjoy tea?</h3><div class="opts">
<button class="opt" data-score="everyday">First thing in the morning, with the family <span>→</span></button>
<button class="opt" data-score="exceptional">In the evening, to switch off <span>→</span></button>
<button class="opt" data-score="green">During the day, instead of sugary drinks <span>→</span></button></div></div>
<div class="q"><h3>What matters most when you buy?</h3><div class="opts">
<button class="opt" data-score="everyday">Value and a big pack that lasts <span>→</span></button>
<button class="opt" data-score="exceptional">Taste, quality and how it feels <span>→</span></button>
<button class="opt" data-score="green">Clean ingredients – nothing added <span>→</span></button></div></div>
<div class="q"><h3>Who is it for?</h3><div class="opts">
<button class="opt" data-score="everyday">The whole household <span>→</span></button>
<button class="opt" data-score="exceptional">Me – or someone I want to thank <span>→</span></button>
<button class="opt" data-score="green">Me and my health goals <span>→</span></button></div></div>
<div class="result t-clay" data-r="everyday"><p class="label" style="color:var(--clay-t)">Your match</p><h3 style="color:#fff;margin:8px 0">Everyday Family Pack</h3><p>100 tea bags of bright, medium-strength Ceylon tea – the same trusted taste for the whole family, every morning.</p><p style="margin-top:18px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn saffron sm" href="shop/everyday.html">See the Family Pack →</a><button class="btn ghost sm" data-restart>Start again</button></p></div>
<div class="result t-plum" data-r="exceptional"><p class="label" style="color:var(--gold)">Your match</p><h3 style="color:#fff;margin:8px 0">Exceptional Relax &amp; Gift Collection</h3><p>Hand-picked teas and infusions for a calm five minutes – and a gift box when you want to say thank you.</p><p style="margin-top:18px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn saffron sm" href="shop/exceptional.html">Explore Exceptional →</a><button class="btn ghost sm" data-restart>Start again</button></p></div>
<div class="result t-mint" data-r="green"><p class="label" style="color:var(--leaf)">Your match</p><h3 style="margin:8px 0">Ceylon Green Tea &amp; Wellness</h3><p>Five natural flavours with no added sugar – grown, hand-plucked and packed in Sri Lanka.</p><p style="margin-top:18px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn leaf sm" href="shop/green-wellness.html">Discover green tea →</a><button class="btn ghost sm" data-restart style="color:var(--forest)">Start again</button></p></div>
</div></div></div></section>

<section style="padding-top:40px"><div class="wrap">
<div class="sec-head"><div><p class="label">Garden to cup</p><h2 class="rv">From one bud to your cup.</h2></div><p class="rv">Swipe the journey. Every step happens in Sri Lanka – that's why it tastes fresh.</p></div>
<div class="journey">
<div class="step rv"><span class="n">01</span><h3>Grown</h3><p>In Sri Lanka's tea gardens, from the misty hill country to the lowlands.</p><span class="ico">⛰</span></div>
<div class="step rv" style="--d:.08s"><span class="n">02</span><h3>Hand-picked</h3><p>Two leaves and a bud at a time – the plucker's standard for quality.</p><span class="ico">🌿</span></div>
<div class="step rv" style="--d:.16s"><span class="n">03</span><h3>Tasted</h3><p>Selected by tea tasters for brightness, strength and character.</p><span class="ico">☕</span></div>
<div class="step rv" style="--d:.24s"><span class="n">04</span><h3>Packed at source</h3><p>Sealed fresh in Sri Lanka and carrying the Lion Logo of pure Ceylon tea.</p><span class="ico">📦</span></div>
<div class="step rv" style="--d:.32s"><span class="n">05</span><h3>Gives back</h3><p>A share of every cup supports the MJF Foundation and Dilmah Conservation.</p><span class="ico">✦</span></div>
</div></div></section>

<section style="padding-top:40px"><div class="wrap brew" data-brew>
<div><p class="label">Brew timer</p><h2 class="rv">The perfect cup is a timing thing.</h2>
<p class="muted rv" style="margin-top:14px">Pick your tea, start the timer, and we'll tell you when it's ready.</p>
<div class="seg" role="group" aria-label="Tea type">
<button aria-pressed="true" data-secs="240" data-temp="100°C" data-label="3–5 min">Black tea</button>
<button aria-pressed="false" data-secs="150" data-temp="70–80°C" data-label="2–3 min">Green tea</button>
<button aria-pressed="false" data-secs="240" data-temp="100°C" data-label="3–5 min">Herbal infusion</button>
<button aria-pressed="false" data-secs="300" data-temp="100°C" data-label="5 min">Milk tea</button></div>
<div class="spec"><div><span class="muted">Water</span><b data-temp>100°C</b></div><div><span class="muted">Steep</span><b data-mins>3–5 min</b></div></div>
<button class="btn" data-go>Start brewing</button></div>
<div class="ring"><svg viewBox="0 0 260 260" aria-hidden="true"><circle class="bgc" cx="130" cy="130" r="120"/><circle class="fg" cx="130" cy="130" r="120"/></svg><div class="time"><div><b>4:00</b><br><span class="muted">ready when you are</span></div></div></div>
</div></section>

<section style="padding-top:40px"><div class="wrap">
<div class="sec-head"><div><p class="label">A purpose beyond profit</p><h2 class="rv">Every cup gives back.</h2></div><p class="rv">"When you choose Dilmah, you choose a tea that cares. You support the people who grew it and the land that nurtured it."</p></div>
<div class="counters">
<div class="counter rv"><b data-count="1988">1988</b><span class="muted">the year Merrill J. Fernando founded Dilmah</span></div>
<div class="counter rv" style="--d:.1s"><b data-count="100" data-suffix="+">100+</b><span class="muted">countries enjoy Dilmah</span></div>
<div class="counter rv" style="--d:.2s"><b data-count="100" data-suffix="%">100%</b><span class="muted">single-origin Ceylon tea</span></div>
<div class="counter rv" style="--d:.3s"><b>Carbon</b><span class="muted">neutral range, certified</span></div>
</div></div></section>

<section style="padding-top:40px"><div class="wrap">
<div class="sec-head"><div><p class="label">@dilmah.ddm.project</p><h2 class="rv">From our social pages.</h2></div><p class="rv">Family moments on Facebook, quiet rituals on Instagram, quick brews on TikTok and the full story on YouTube.</p></div>
<div class="wall">
<a class="rv" href="#"><img src="assets/img/posts/E1.jpg" alt="Everyday post: 100 cups of the same trusted taste" loading="lazy"><span>Facebook</span></a>
<a class="rv" style="--d:.05s" href="#"><img src="assets/img/posts/X1.jpg" alt="Exceptional post: your five-minute reset" loading="lazy"><span>Instagram</span></a>
<a class="rv" style="--d:.1s" href="#"><img src="assets/img/posts/G1.jpg" alt="Green Wellness post: 0 sugar, 100% natural" loading="lazy"><span>Instagram</span></a>
<a class="rv" style="--d:.15s" href="#"><img src="assets/img/posts/B3.jpg" alt="Story post: garden to cup in 30 seconds" loading="lazy"><span>TikTok</span></a>
<a class="rv" style="--d:.2s" href="#"><img src="assets/img/posts/G2.jpg" alt="Green Wellness post: what's really in your green tea" loading="lazy"><span>YouTube</span></a>
<a class="rv" style="--d:.25s" href="#"><img src="assets/img/posts/X2.jpg" alt="Exceptional post: gifts that say you care" loading="lazy"><span>Instagram</span></a>
</div></div></section>

<section style="padding-top:20px"><div class="wrap"><div class="tile t-plum rv" style="min-height:0;padding:clamp(30px,5vw,60px);flex-direction:row;align-items:center;flex-wrap:wrap;gap:24px">
<div style="flex:1;min-width:260px"><p class="label" style="color:var(--gold)">Gifting season</p><h2 style="color:#fff">Celebrations are coming. Gift something meaningful.</h2></div>
<a class="btn saffron" href="corporate-gifting.html">Plan a corporate gift <span class="arr">→</span></a></div></div></section>
""", "Home")

# ---------------------------------------------------------------- RANGE PAGES
def range_page(path, title, desc, slot, label, h1, lead, color_cls, btn, body):
    r = "../"
    side = f'<div class="glass-card rv" style="--d:.5s">{img(r, slot.replace("pack", "pack"), "", "", True)}</div>'
    page(path, title, desc, phero(r, slot, '<a href="../index.html">Home</a> / Teas', label, h1, lead) + body, None)

r = "../"
page("shop/everyday.html", "Dilmah Premium Ceylon Tea Family Pack – 100 Tea Bags",
 "Dilmah tea bags for the whole family: Premium Ceylon Tea, 100 tea bags of single-origin black tea. See tea prices in Sri Lanka and where to buy near you.",
phero(r, "family-morning", '<a href="../index.html">Home</a> / Teas / Everyday', "Everyday · Family Pack", "100 cups of the same trusted taste.", "Dilmah Premium Ceylon Tea – single-origin Ceylon black tea in a family pack of 100 tea bags. අපේ උදේ පටන් ගන්නේ Dilmah එක්ක.",
 f'<div class="glass-card rv" style="--d:.4s;max-width:300px;justify-self:end"><b style="font-family:Fraunces;font-size:3rem;color:var(--saffron);line-height:1">100</b><br>tea bags · bright, medium strength · great plain or with milk</div>') + f"""
<section><div class="wrap split">
<div class="media rv">{img(r, "pack-everyday", "Dilmah Everyday Family Pack")}</div>
<div class="rv"><p class="label">At a glance</p><h2>Made for families who start the day together.</h2>
<table class="tbl" style="margin-top:24px"><tr><th>Tea</th><td>Single-origin Ceylon black tea</td></tr><tr><th>Pack</th><td>100 tea bags (family pack)</td></tr><tr><th>Taste</th><td>Bright, medium strength</td></tr><tr><th>Brew</th><td>Boiling water, 3–5 minutes</td></tr><tr><th>Origin</th><td>Grown and packed in Sri Lanka</td></tr></table>
<p style="margin-top:26px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn clay" href="../where-to-buy.html">Find it near you <span class="arr">→</span></a><a class="btn ghost" href="../tea-moments/recipes.html">Family recipes</a></p></div>
</div></section>
<section style="padding-top:0"><div class="wrap bento">
<div class="tile t-surface c2 rv"><span style="font-size:2rem">👨‍👩‍👧</span><div><h3 style="color:var(--forest)">Made for families</h3><p class="muted">A big pack means more cups and fewer trips to the shop.</p></div></div>
<div class="tile t-surface c2 rv" style="--d:.1s"><span style="font-size:2rem">🦁</span><div><h3 style="color:var(--forest)">Lion Logo quality</h3><p class="muted">100% pure Ceylon tea, packed in Sri Lanka.</p></div></div>
<div class="tile t-clay c2 rv" style="--d:.2s"><span style="font-size:2rem">🏪</span><div><h3>Easy to find</h3><p style="opacity:.9">At supermarkets and local shops island-wide.</p></div></div>
</div></section>""", "Everyday")

page("shop/exceptional.html", "Dilmah Exceptional Tea Gift Collection | Chamomile, Herbal & Gourmet Tea",
 "The Dilmah Exceptional collection: hand-picked gourmet teas and herbal infusions such as chamomile and jasmine green tea, in elegant gift boxes.",
phero(r, "evening-reset", '<a href="../index.html">Home</a> / Teas / Exceptional', "Exceptional · Relax &amp; Gift", "Your <em>five-minute</em> reset.", "Hand-picked teas and herbal infusions, selected for fragrance and character. Tagged bags keep it quick – boil, steep, breathe.") + f"""
<section><div class="wrap split">
<div class="rv"><p class="label">Calm in a cup</p><h2>Five quiet minutes. You've earned them.</h2>
<p class="muted" style="margin-top:16px">After hours on site or back-to-back meetings, a cup of Natural Jasmine Green Tea or a chamomile infusion turns the end of the day into a ritual.</p>
<div class="flav" style="grid-template-columns:repeat(3,1fr);margin-top:26px" data-flavours>
<button style="background:#6B4E70" data-note="floral and calming, a gentle green tea for the evening." aria-pressed="false"><span>✿</span><b>Jasmine Green</b></button>
<button style="background:#8C6A3A" data-note="soft, honeyed and naturally caffeine-free, ideal before sleep." aria-pressed="false"><span>❀</span><b>Chamomile</b></button>
<button style="background:#4A2E4F" data-note="rich gourmet black tea for a slow weekend cup." aria-pressed="false"><span>☕</span><b>Gourmet Black</b></button></div>
<div class="flav-note muted">Tap a tea to read its character.</div></div>
<div class="media rv" style="--d:.1s">{img(r, "pack-exceptional", "Exceptional Relax and Gift Collection box")}</div>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="tile t-plum rv" style="min-height:0;padding:clamp(30px,5vw,56px);flex-direction:row;align-items:center;flex-wrap:wrap;gap:24px">
<div style="flex:1;min-width:260px"><p class="label" style="color:var(--gold)">Gift-ready</p><h2 style="color:#fff">A healthy, thoughtful gift for colleagues, clients and hosts.</h2></div>
<a class="btn saffron" href="../corporate-gifting.html">Order gifts for your team <span class="arr">→</span></a></div></div></section>""", "Exceptional")

page("shop/green-wellness.html", "Dilmah Ceylon Green Tea – 100% Natural, No Added Sugar",
 "Dilmah green tea in Sri Lanka: Pure, Jasmine, Lemongrass, Moroccan Mint and Ginger. All natural, no added sugar, grown and packed in Sri Lanka.",
phero(r, "healthy-routine", '<a href="../index.html">Home</a> / Teas / Green Wellness', "Green Wellness", "5 flavours. 0 sugar. 100% natural.", "Dilmah Ceylon Green Tea is grown, hand-plucked and packed in Sri Lanka – with nothing added.") + f"""
<section><div class="wrap">
<div class="sec-head"><div><p class="label">Choose your flavour</p><h2 class="rv">Just green tea. Nothing to hide.</h2></div><p class="rv">Every flavour uses Ceylon green tea and natural ingredients only. Tap one to see what's inside.</p></div>
<div class="rv"><div class="flav" data-flavours>
<button style="background:#2E7D4F" data-note="ingredients: Ceylon green tea. Clean, gentle and bright." aria-pressed="false"><span>01</span><b>Pure Green</b></button>
<button style="background:#7B5EA7" data-note="ingredients: Ceylon green tea, natural jasmine. Floral and calming." aria-pressed="false"><span>02</span><b>Jasmine</b></button>
<button style="background:#7E8E22" data-note="ingredients: Ceylon green tea, lemongrass. Fresh and citrusy." aria-pressed="false"><span>03</span><b>Lemongrass</b></button>
<button style="background:#2A8C86" data-note="ingredients: Ceylon green tea, spearmint. Cool and refreshing." aria-pressed="false"><span>04</span><b>Moroccan Mint</b></button>
<button style="background:#B86E12" data-note="ingredients: Ceylon green tea, ginger. Warm with a gentle bite." aria-pressed="false"><span>05</span><b>Ginger</b></button>
</div><div class="flav-note muted">Tap a flavour to see its ingredients.</div></div>
</div></section>
<section style="padding-top:0"><div class="wrap split">
<div class="rv"><p class="label">Why Ceylon green tea</p><h2>Proof, not promises.</h2>
<table class="tbl" style="margin-top:24px"><tr><th>Added sugar</th><td>None</td></tr><tr><th>Artificial flavours</th><td>None</td></tr><tr><th>Origin</th><td>Grown, hand-plucked and packed in Sri Lanka</td></tr><tr><th>Brew</th><td>70–80°C water, 2–3 minutes</td></tr></table>
<p style="margin-top:26px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn leaf" href="../where-to-buy.html">Where to buy <span class="arr">→</span></a><a class="btn ghost" href="../tea-moments/green-tea-benefits.html">Green tea benefits</a></p></div>
<div class="media rv" style="--d:.1s">{img(r, "pack-green", "Ceylon Green Tea range")}</div>
</div></section>""", "Green Wellness")

# ---------------------------------------------------------------- STORY
r = ""
page("our-story.html", "Our Story – Dilmah Ceylon Tea Company | Garden to Cup",
 "The story of the Dilmah Ceylon tea company: founded in 1988 by Merrill J. Fernando to bring pure Ceylon tea from garden to cup, with a purpose beyond profit.",
phero(r, "lineup", '<a href="index.html">Home</a> / Our Story', "Our story", "A family tea with a <em>purpose</em> beyond profit.", "Founded in 1988 by Merrill J. Fernando, a third-generation tea taster, to bring authentic Ceylon tea straight from the gardens to the people who drink it.") + f"""
<section id="garden-to-cup"><div class="wrap split">
<div class="prose rv"><p class="label">Garden to cup</p><h2 style="margin-top:8px">Pure Ceylon tea, handled by the people who grew it.</h2>
<p>For decades, Ceylon tea left Sri Lanka in bulk and was blended and packed abroad. Merrill J. Fernando started Dilmah to change that: one family brand that grows, picks, tastes and packs its own tea in Sri Lanka.</p>
<p>Today, Dilmah is enjoyed in more than 100 countries – and it is still packed at source, so every cup carries the freshness and the Lion Logo of pure Ceylon tea.</p></div>
<div class="media rv" style="--d:.1s">{img(r, "two-leaves-bud", "Two leaves and a bud held by a tea plucker")}</div>
</div></section>
<section id="purpose" style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><p class="label">A purpose beyond profit</p><h2 class="rv">Every cup gives back.</h2></div></div>
<div class="bento">
<div class="tile t-forest c2 rv"><span style="font-size:2rem">🤝</span><div><h3>MJF Charitable Foundation</h3><p style="opacity:.85;margin-top:6px">A share of earnings supports communities in the tea gardens and beyond.</p></div></div>
<div class="tile t-mint c2 rv" style="--d:.1s"><span style="font-size:2rem">🌿</span><div><h3>Dilmah Conservation</h3><p style="margin-top:6px">Programmes that protect Sri Lanka's forests, wildlife and biodiversity.</p></div></div>
<div class="tile t-saffron c2 rv" style="--d:.2s"><span style="font-size:2rem">🌍</span><div><h3>Carbon neutral</h3><p style="margin-top:6px">The whole range is certified carbon neutral.</p></div></div>
</div></div></section>""", "Our Story")

# ---------------------------------------------------------------- GIFTING
page("corporate-gifting.html", "Corporate Tea Gifts in Sri Lanka | Dilmah",
 "Corporate gifts in Sri Lanka from Dilmah: Exceptional tea gift boxes for staff, clients and events, with custom notes.",
phero(r, "corporate-gifts", '<a href="index.html">Home</a> / Corporate Gifting', "Corporate gifting", "Gifts that say <em>you care.</em>", "Healthy, elegant tea gifts for staff celebrations, client thank-yous, conferences and festive seasons.") + """
<section><div class="wrap">
<div class="bento">
<div class="tile t-plum c2 rv"><span style="font-size:2rem">🎁</span><div><h3>Curated boxes</h3><p style="opacity:.85;margin-top:6px">Exceptional teas and infusions, or a green tea mix for wellness-minded teams.</p></div></div>
<div class="tile t-surface c2 rv" style="--d:.1s"><span style="font-size:2rem">✍️</span><div><h3 style="color:var(--forest)">A personal note</h3><p class="muted" style="margin-top:6px">A custom message card for every recipient.</p></div></div>
<div class="tile t-saffron c2 rv" style="--d:.2s"><span style="font-size:2rem">🚚</span><div><h3>Island-wide</h3><p style="margin-top:6px">Delivered to offices and event venues across Sri Lanka.</p></div></div>
</div>
<div class="split" style="margin-top:70px;align-items:start">
<div class="rv"><p class="label">How it works</p><h2>Three steps to a thoughtful gift.</h2></div>
<div class="faq rv">
<details open><summary>1. Tell us the occasion</summary><p>Share the number of gifts, the date and the kind of event.</p></details>
<details><summary>2. Choose the box and message</summary><p>Pick from Exceptional, Green Wellness or a mix, and add your note.</p></details>
<details><summary>3. Approve and relax</summary><p>Approve the quote and the gifts arrive on time, ready to hand out.</p></details>
<p style="margin-top:24px"><a class="btn plum" href="contact.html">Start a gifting enquiry <span class="arr">→</span></a></p></div>
</div></div></section>""", "Gifting")

# ---------------------------------------------------------------- TEA MOMENTS
r = "../"
def article_card(r, slot, tag, title, href, d=0):
    return f'<a class="card rv" style="--d:{d}s" href="{href}"><div class="img">{img(r, slot, "")}</div><div class="body"><span class="label">{tag}</span><h3>{title}</h3><span class="muted">Read →</span></div></a>'
page("tea-moments/index.html", "Tea Moments – Brewing Guides, Recipes & Wellness | Dilmah",
 "Tea Moments by Dilmah: how to brew Ceylon tea, family tea recipes and green tea benefits.",
phero(r, "blog-brewing", '<a href="../index.html">Home</a> / Tea Moments', "Tea Moments", "Get more from every cup.", "Brewing guides, recipes and honest wellness reads.") + f"""
<section><div class="wrap cards3">
{article_card(r, "two-leaves-bud", "Wellness · 5 min", "Green tea benefits: what the research says", "green-tea-benefits.html")}
{article_card(r, "blog-brewing", "Brewing guide · 3 min", "How to brew the perfect cup of Ceylon tea", "brewing-guide.html", .1)}
{article_card(r, "blog-ginger", "Recipes · 4 min", "3 family tea recipes for rainy evenings", "recipes.html", .2)}
</div></section>""", "Tea Moments")

page("tea-moments/brewing-guide.html", "How to Brew the Perfect Cup of Ceylon Tea | Dilmah Tea Moments",
 "How to brew Dilmah tea: water temperatures and steeping times for black tea, green tea and herbal infusions.",
phero(r, "blog-brewing", '<a href="../index.html">Home</a> / <a href="index.html">Tea Moments</a>', "Brewing guide", "How to brew the perfect cup.", "Small changes in water temperature and time make a big difference.") + """
<section><div class="wrap prose">
<table class="tbl"><tr><th>Tea</th><th>Water</th><th>Steep</th></tr><tr><td>Black tea</td><td>95–100°C</td><td>3–5 minutes</td></tr><tr><td>Green tea</td><td>70–80°C</td><td>2–3 minutes</td></tr><tr><td>Oolong tea</td><td>80–90°C</td><td>2–3 minutes</td></tr><tr><td>Herbal infusions</td><td>95–100°C</td><td>3–5 minutes</td></tr></table>
<p style="font-size:.85rem;margin-top:8px">Based on Dilmah's published brewing recommendations. Try the brew timer on the <a href="../index.html#finder">home page</a>.</p>
<h2>Five steps to a better cup</h2>
<ol><li>Use fresh, cold water and heat it to the right temperature.</li><li>Warm the cup or pot first.</li><li>Use one tea bag per cup.</li><li>Time the steep – longer is stronger, not better.</li><li>Taste before adding milk or sugar.</li></ol>
</div></section>""", "Tea Moments")

page("tea-moments/recipes.html", "3 Family Tea Recipes – Ginger Tea, Milk Tea & Iced Tea | Dilmah",
 "Easy Ceylon tea recipes for the family: ginger plain tea, Ceylon milk tea and iced jasmine green tea.",
phero(r, "blog-ginger", '<a href="../index.html">Home</a> / <a href="index.html">Tea Moments</a>', "Recipes", "3 family tea recipes for rainy evenings.", "Simple recipes made with everyday Dilmah tea.") + """
<section><div class="wrap cards3">
<div class="card rv"><div class="body"><span class="label">Serves 4</span><h3>Ginger plain tea</h3><ol class="muted" style="padding-left:18px"><li>Boil 4 cups of water with a thumb of crushed ginger.</li><li>Add 4 Family Pack tea bags; steep 4 minutes.</li><li>Serve with jaggery on the side.</li></ol></div></div>
<div class="card rv" style="--d:.1s"><div class="body"><span class="label">Serves 4</span><h3>Ceylon milk tea</h3><ol class="muted" style="padding-left:18px"><li>Brew 4 tea bags in 2 cups of boiling water for 5 minutes.</li><li>Add 2 cups of hot milk.</li><li>Sweeten to taste and pour from a height for froth.</li></ol></div></div>
<div class="card rv" style="--d:.2s"><div class="body"><span class="label">Serves 2</span><h3>Iced jasmine green tea</h3><ol class="muted" style="padding-left:18px"><li>Steep 2 jasmine green tea bags in 1 cup of 80°C water for 3 minutes.</li><li>Cool, then pour over ice.</li><li>Add lime and mint.</li></ol></div></div>
</div></section>""", "Tea Moments")

page("tea-moments/green-tea-benefits.html", "Green Tea Benefits: What the Research Says | Dilmah",
 "Green tea benefits explained: what green tea contains, what drinking green tea can and cannot do, and how to choose a natural Ceylon green tea.",
phero(r, "two-leaves-bud", '<a href="../index.html">Home</a> / <a href="index.html">Tea Moments</a>', "Wellness", "Green tea benefits: what the research says.", "A plain-language look at drinking green tea – and what to check on the pack.") + """
<section><div class="wrap prose">
<h2>What is in green tea?</h2><p>Green tea comes from the same plant as black tea, but the leaves are heated soon after picking instead of being oxidised. This keeps more of the plant compounds called catechins and gives green tea its lighter colour and fresh taste. It also contains less caffeine than coffee.</p>
<h2>What can drinking green tea do?</h2><p>Unsweetened green tea is a simple way to drink more fluids without sugar. Researchers continue to study catechins, but green tea is a drink, not a medicine: it works best as part of a balanced diet and active lifestyle. Speak to a doctor before using any tea for a health condition.</p>
<h2>How to choose a good green tea</h2><ul><li><b>Read the ingredients:</b> tea and natural ingredients only, no added sugar.</li><li><b>Check the origin:</b> know where it was grown and packed.</li><li><b>Brew it right:</b> 70–80°C water for 2–3 minutes avoids bitterness.</li></ul>
<p><a class="btn leaf" href="../shop/green-wellness.html">Explore Green Wellness <span class="arr">→</span></a></p>
</div></section>""", "Tea Moments")

# ---------------------------------------------------------------- WHERE TO BUY + CONTACT
r = ""
page("where-to-buy.html", "Where to Buy Dilmah Tea Near You | Sri Lanka",
 "Where to buy Dilmah tea near you: leading supermarkets, local shops and online in Sri Lanka.",
phero(r, "hero", '<a href="index.html">Home</a> / Where to Buy', "Where to buy", "Find Dilmah near you.", "Dilmah teas are on the shelf at supermarkets and local shops across Sri Lanka.") + """
<section><div class="wrap">
<div class="stores">
<div class="card rv"><div class="body"><span class="label">Supermarkets</span><h3>Island-wide chains</h3><p>Keells, Cargills Food City, Arpico Super Centre and Glomark outlets.</p></div></div>
<div class="card rv" style="--d:.1s"><div class="body"><span class="label">Near home</span><h3>Neighbourhood shops</h3><p>Ask for the Everyday Family Pack at your local grocery.</p></div></div>
<div class="card rv" style="--d:.2s"><div class="body"><span class="label">Online</span><h3>Grocery apps</h3><p>Order through supermarket apps and online grocery services.</p></div></div>
</div>
<p class="note" style="margin-top:30px">Concept site: an interactive store-locator map would sit here. Availability varies by outlet.</p>
</div></section>""", "Where to Buy")

page("contact.html", "Contact | Dilmah Rebrand Concept",
 "Contact page for the Dilmah rebrand concept website.",
phero(r, "blog-brewing", '<a href="index.html">Home</a> / Contact', "Contact", "We'd love to hear from you.", "Questions about our teas, gifting or tea moments.") + """
<section><div class="wrap split" style="align-items:start">
<div class="prose rv"><h2 style="margin-top:0">Ways to reach us</h2><p>In the full website, this page offers WhatsApp, Facebook Messenger, phone and email, plus a corporate gifting form.</p><p>This is a student concept, so no real contact details are listed. For real Dilmah products, please use the official Dilmah website.</p></div>
<form class="form rv" data-demo><p class="note">Demo form for the assignment. It does not send or store anything.</p>
<label>Enquiry type<select><option>Product question</option><option>Corporate gifting</option><option>Feedback</option></select></label>
<label>Message<textarea rows="4" placeholder="Type a sample message"></textarea></label>
<button class="btn" type="submit">Send (demo)</button></form>
</div></section>""", None)

open(".nojekyll", "w").close()
os.makedirs("assets/img/gemini", exist_ok=True)
open("assets/img/gemini/README.md", "w").write(
"# Gemini images\n\nUpload your Gemini images here as .jpg using these exact names; the site uses them automatically "
"(no rebuild needed). Until a file exists, the page shows a free fallback photo.\n\n" +
"\n".join(f"- `{k}.jpg`" for k in SLOTS) + "\n")
open("README.md", "w").write("# Dilmah – rebrand concept website\n\nAcademic concept website for the SLIM Diploma in Digital Marketing (DDM I 2026) Part II assignment, *Digital Strategy Simulation*. "
"Unofficial rebrand concept; not affiliated with or endorsed by Dilmah Ceylon Tea Company PLC. Nothing is sold through this site.\n\n"
"Static HTML/CSS/JS, deployed with GitHub Pages. Regenerate pages with `python build.py`. Swap images by uploading to `assets/img/gemini/` (see the README there).\n\n" + CREDITS + "\n")
print("built")
