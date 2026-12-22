#!/usr/bin/env python3
"""Builds the Tea Moments concept site (SLIM DDM Part II, Dilmah strategy)."""
import os
OUT = os.path.dirname(os.path.abspath(__file__))

NAV = [('index.html', 'Home', 'මුල් පිටුව'), ('teas.html', 'Our Teas', 'අපේ තේ'),
       ('our-story.html', 'Our Story', 'අපේ කතාව'), ('tea-inspiration.html', 'Tea Inspiration', 'තේ අදහස්'),
       ('where-to-buy.html', 'Where to Buy', 'මිලදී ගැනීමට'), ('contact.html', 'Contact', 'සම්බන්ධ වන්න')]

ICONS = {
 'index.html': '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
 'teas.html': '<path d="M4 8h13v5a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6z"/><path d="M17 10h1.5a2.5 2.5 0 0 1 0 5H17"/>',
 'tea-inspiration.html': '<path d="M5 4h11l3 3v13H5z"/><path d="M8 10h8M8 14h8M8 18h5"/>',
 'where-to-buy.html': '<path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 'contact.html': '<path d="M4 5h16v12H8l-4 3z"/>'}
MNAV = [('index.html', 'Home'), ('teas.html', 'Teas'), ('tea-inspiration.html', 'Ideas'), ('where-to-buy.html', 'Stores'), ('contact.html', 'Contact')]


def page(fname, title, desc, body):
    nav = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == fname else ""} data-si="{s}">{e}</a>' for h, e, s in NAV)
    mnav = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == fname else ""}><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true">{ICONS[h]}</svg>{l}</a>' for h, l in MNAV)
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#014F53">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/hero.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500..800&family=Inter:wght@400;500;600;700&family=Noto+Sans+Sinhala:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<a href="#main" style="position:absolute;left:-999px">Skip to content</a>
<div class="concept"><b>Student concept.</b> An academic exercise for the SLIM Diploma in Digital Marketing. Not an official Dilmah website; nothing is sold here. For real products visit <a href="https://www.dilmahtea.com" style="color:#E3C46A">dilmahtea.com</a>.</div>
<header class="top"><div class="wrap bar">
<a class="mark" href="index.html"><b>Tea Moments</b><span>Dilmah strategy concept</span></a>
<nav class="main" aria-label="Main">{nav}</nav>
<div class="lang" role="group" aria-label="Language"><button data-l="en" aria-pressed="true">EN</button><button data-l="si" aria-pressed="false">සිං</button></div>
<a class="btn" href="where-to-buy.html" data-si="වෙළඳසැලක් සොයන්න">Find a store</a>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<div class="cols">
<div><p style="font-family:'Playfair Display',serif;font-size:1.5rem;color:#fff;margin-bottom:.4em">Tea Moments</p>
<p>A redesigned home for three everyday tea moments, built as a student strategy for Dilmah, the family-owned Ceylon tea company.</p></div>
<div><h4>Our Teas</h4><a href="teas.html#everyday">Everyday family tea</a><a href="teas.html#evening">Evening green tea</a><a href="teas.html#wellness">Caffeine-free wellness</a><a href="teas.html#gift">Gifting</a></div>
<div><h4>Explore</h4><a href="our-story.html">Our Story</a><a href="tea-inspiration.html">Tea Inspiration</a><a href="where-to-buy.html">Where to Buy</a><a href="contact.html">Contact</a></div>
<div><h4>Official Dilmah</h4><a href="https://www.dilmahtea.com" rel="noopener">dilmahtea.com</a><a href="https://shop.dilmahtea.com" rel="noopener">Official online shop</a></div>
</div>
<p class="disc">Academic concept by Shehan Welagedara for SLIM DDM I 2026, Part II (Digital Strategy Simulation). Not affiliated with or endorsed by Dilmah Ceylon Tea Company PLC. Product names belong to their owner and are used for study only. Prices were checked at Glomark and SPAR Sri Lanka in December 2026 and may change. Photography generated with Google Gemini for this concept.</p>
</div></footer>
<nav class="mnav" aria-label="Quick links">{mnav}</nav>
<script src="assets/site.js"></script>
</body>
</html>'''
    open(os.path.join(OUT, fname), 'w', encoding='utf-8').write(html)


PRODUCTS = [
 dict(id='c1', anchor='everyday', cls='', img='family', tag='Everyday family tea', tag_si='දිනපතා පවුලේ තේ',
      name='Premium Ceylon Leaf Tea 400g', price='Rs 1,480', per='about Rs 7 a cup',
      line='Every morning, the same trusted cup.', line_si='සෑම උදෑසනකම, විශ්වාසවන්ත එකම තේ කෝප්පය.',
      facts=['Strong, bright Ceylon black tea', 'About 200 cups in one resealable pack', 'Made for milk tea and plain tea'],
      who=('ramani', 'Ramani, Nuwara Eliya', 'One pack that lasts the month and tastes the same every day.')),
 dict(id='c2', anchor='evening', cls='p2', img='evening', tag='Evening wind-down', tag_si='සවස විවේකය',
      name='Sunset in Paradise, 40 bags', price='Rs 1,200', per='Rs 30 a cup',
      line='End the day softly.', line_si='දවස සැහැල්ලුවෙන් අවසන් කරන්න.',
      facts=['Single-origin Ceylon green tea', 'Alphonso mango, ginger, nutmeg and vanilla', '40 bags, easy to share with friends'],
      who=('sachini', 'Sachini, Colombo', 'A calm cup after site work, and a box I can share.')),
 dict(id='c3', anchor='wellness', cls='p3', img='wellness', tag='Wellness, no caffeine', tag_si='සුවය, කැෆේන් නැතිව',
      name='Ceylon Cinnamon with Ginger and Cardamom', price='Rs 2,000', per='Rs 100 a cup',
      line='True cinnamon. Zero caffeine.', line_si='සැබෑ කුරුඳු. කැෆේන් නැත.',
      facts=['Real Ceylon cinnamon with ginger and cardamom', 'Star anise and peppermint', 'Naturally caffeine-free, 20 bags'],
      who=('james', 'James, Negombo', 'I want to know where it comes from and what is in it.')),
]


def card(p):
    facts = ''.join(f'<li>{f}</li>' for f in p['facts'])
    return f'''<article class="card {p['cls']} reveal" id="{p['id']}">
<img src="assets/img/{p['img']}.jpg" alt="" loading="lazy" width="1200" height="900">
<div class="body"><p class="tag" data-si="{p['tag_si']}">{p['tag']}</p>
<h3>{p['name']}</h3>
<div class="price"><b>{p['price']}</b><span>{p['per']}</span></div>
<ul class="facts">{facts}</ul>
<a class="btn ghost" href="teas.html#{p['anchor']}">Discover</a></div></article>'''


# ---------- HOME ----------
home = f'''
<section class="hero">
<img src="assets/img/hero.jpg" alt="A cup of tea on a wooden rail above misty tea hills at sunrise" width="2000" height="1125">
<div class="wrap">
<p class="eyebrow" style="color:#E3C46A">Single-origin Ceylon tea, packed at source</p>
<h1 data-si="ඔබේ තේ මොහොත සොයාගන්න.">Find your tea moment.</h1>
<p class="lede">Three teas for three moments of a Sri Lankan day: the family morning, the evening wind-down, and the caffeine-free wellness cup.</p>
<div class="finder" role="group" aria-label="Moment finder">
<p data-si="ඔබට තේ අවශ්‍ය කුමන මොහොතටද?">When do you most want a cup?</p>
<div class="chips">
<button class="chip" data-m="morning" aria-pressed="false" data-si="පවුලත් එක්ක උදෑසන">Morning with family</button>
<button class="chip" data-m="evening" aria-pressed="false" data-si="සවස විවේකය">Evening wind-down</button>
<button class="chip" data-m="wellness" aria-pressed="false" data-si="සුවය, කැෆේන් නැතිව">Wellness, no caffeine</button>
</div>
<p class="result" id="finder-result" aria-live="polite" data-si="ඔබේ තේ බලන්න මොහොතක් තෝරන්න.">Pick a moment to see your tea.</p>
</div></div></section>

<section class="band"><div class="wrap">
<div class="head"><p class="eyebrow">Our teas</p><h2 data-si="දවසේ මොහොත් තුනකට තේ තුනක්">Three teas, three moments</h2>
<p>Each tea is chosen for a real routine and a real budget, from a pack that serves a family for a month to a premium caffeine-free infusion.</p></div>
<div class="grid3">{''.join(card(p) for p in PRODUCTS)}</div>
</div></section>

<section class="band dark"><div class="wrap">
<div class="trust">
<div class="reveal"><b>1988</b>Family tea brand founded by Merrill J. Fernando</div>
<div class="reveal"><b>15%</b>of pre-tax profits fund the MJF Foundation and Dilmah Conservation</div>
<div class="reveal"><b>Garden</b>to cup: picked, packed and branded in Sri Lanka</div>
<div class="reveal"><b>EN + සිං</b>The whole journey in English and Sinhala</div>
</div></div></section>

<section class="band paper"><div class="wrap grid2">
<div class="reveal"><p class="eyebrow">Value you can measure</p>
<h2 data-si="කෝප්පයක වියදම ගණනය කරන්න">What does a month of tea cost?</h2>
<p>Move the sliders to see the monthly cost of each tea for your household. A 400g pack makes about 200 cups at 2g per cup.</p>
<div class="who" style="margin-top:22px"><img src="assets/img/ramani.jpg" alt="" width="64" height="64"><p><b>For families like Ramani's,</b> two cups a day for four people costs about Rs 1,780 a month with the 400g pack.</p></div></div>
<div class="calc reveal">
<label for="cups">Cups per person each day: <span id="cups-v">2</span></label>
<input id="cups" type="range" min="1" max="5" value="2">
<label for="people">People in the household: <span id="people-v">4</span></label>
<input id="people" type="range" min="1" max="8" value="4">
<div class="out" aria-live="polite">
<div><small>Premium Leaf 400g</small><b id="o1"></b></div>
<div><small>Sunset in Paradise</small><b id="o2"></b></div>
<div><small>Cinnamon infusion</small><b id="o3"></b></div>
</div>
<p class="note"><span id="cpm"></span> cups a month. Based on shelf prices in December 2026.</p>
</div></div></section>

<section class="band"><div class="wrap grid2">
<div class="photo reveal"><img src="assets/img/leaf.jpg" alt="A hand holding two tea leaves and a bud" loading="lazy" width="1200" height="1200" style="aspect-ratio:1/1"></div>
<div class="reveal"><p class="eyebrow">Our story</p><h2>Tea is a gift of nature. We pass it on fresh.</h2>
<p>Dilmah was founded on a simple idea: tea grown, picked and packed in Sri Lanka, while it is fresh, by the family that owns the brand. The business shares its success through the MJF Foundation and Dilmah Conservation.</p>
<a class="btn" href="our-story.html">Read our story</a></div>
</div></section>

<section class="band paper"><div class="wrap">
<div class="head"><p class="eyebrow">Tea inspiration</p><h2 data-si="තේ අදහස්">Ideas for every cup</h2></div>
<div class="grid3">
<a class="art reveal" href="tea-inspiration.html#kiri"><img src="assets/img/brew.jpg" alt="" loading="lazy"><div><h3>The perfect family kiri thé</h3><p>Leaf, water and milk in the right order for a strong golden cup.</p></div></a>
<a class="art reveal" href="tea-inspiration.html#cinnamon"><img src="assets/img/ginger.jpg" alt="" loading="lazy"><div><h3>Cinnamon tea benefits, explained</h3><p>What true Ceylon cinnamon is, and why it differs from cassia.</p></div></a>
<a class="art reveal" href="tea-inspiration.html#iced"><img src="assets/img/iced.jpg" alt="" loading="lazy"><div><h3>Sunset iced tea for sharing</h3><p>Turn four Sunset in Paradise bags into a jug for friends.</p></div></a>
</div></div></section>

<section class="band"><div class="wrap grid2">
<div class="reveal"><p class="eyebrow">Where to buy</p><h2 data-si="ඔබට ළඟම වෙළඳසැල">Find Dilmah near you</h2>
<p>All three teas are on the shelves of leading Sri Lankan supermarkets and in the official online shop.</p>
<a class="btn" href="where-to-buy.html" data-si="වෙළඳසැලක් සොයන්න">Find a store</a></div>
<div class="photo reveal"><img src="assets/img/dawn.jpg" alt="Tea hills at dawn" loading="lazy" style="aspect-ratio:16/10"></div>
</div></section>
'''
page('index.html', 'Dilmah Tea Sri Lanka | Ceylon Tea for Every Moment (student concept)',
     'Concept home page: find the Dilmah Ceylon tea for your moment, with Sri Lankan prices, a cost-per-cup calculator and stores near you.', home)


# ---------- TEAS ----------
def detail(p, spec):
    sp = ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in spec)
    face, nm, quote = p['who']
    return f'''<div class="detail" id="{p['anchor']}">
<div class="photo reveal"><img src="assets/img/{p['img']}.jpg" alt="" loading="lazy" style="aspect-ratio:4/5"></div>
<div class="reveal"><p class="tag" data-si="{p['tag_si']}">{p['tag']}</p><h2>{p['name']}</h2>
<p style="font-size:1.15rem">{p['line']}</p>
<p class="si-line">{p['line_si']}</p>
<dl class="spec">{sp}</dl>
<div class="who"><img src="assets/img/{face}.jpg" alt="" width="64" height="64"><p><b>{nm}:</b> "{quote}"</p></div>
<p style="margin-top:22px"><a class="btn" href="where-to-buy.html">Where to buy</a> <a class="btn ghost" href="https://shop.dilmahtea.com" rel="noopener">Official shop</a></p></div></div>'''


teas = f'''
<section class="phero"><img src="assets/img/estate.jpg" alt="">
<div class="wrap"><p class="eyebrow" style="color:#E3C46A">Our teas</p><h1 data-si="අපේ තේ">A tea for every moment of the day</h1>
<p>Choose by when you drink it, not by a long list of blends.</p></div></section>
<section class="paper"><div class="wrap">
{detail(PRODUCTS[0], [('Price', 'Rs 1,480'), ('Pack', '400g leaf'), ('Cups', 'About 200'), ('Best for', 'Family milk tea')])}
{detail(PRODUCTS[1], [('Price', 'Rs 1,200'), ('Pack', '40 tea bags, 80g'), ('Type', 'Ceylon green tea'), ('Best for', 'Evenings and sharing')])}
{detail(PRODUCTS[2], [('Price', 'Rs 2,000'), ('Pack', '20 tea bags'), ('Caffeine', 'None'), ('Best for', 'Daily wellness ritual')])}
</div></section>
<section class="band" id="gift"><div class="wrap grid2">
<div class="photo reveal"><img src="assets/img/gifts.jpg" alt="Wrapped gift boxes beside a laptop and a cup of tea" loading="lazy" style="aspect-ratio:16/10"></div>
<div class="reveal"><p class="eyebrow">Gifting</p><h2>Share a moment</h2><p>A box of Sunset in Paradise makes a thoughtful thank-you for colleagues, and the Cinnamon infusion suits clients who prefer no caffeine. For corporate orders, contact the official Dilmah team.</p>
<a class="btn ghost" href="contact.html">Ask about gifting</a></div></div></section>
'''
page('teas.html', 'Dilmah Tea Price in Sri Lanka | Our Teas (student concept)',
     'Dilmah Premium Ceylon Leaf Tea 400g, Sunset in Paradise and Ceylon Cinnamon with Ginger and Cardamom: prices, cups per pack and who each tea suits.', teas)

# ---------- STORY ----------
story = '''
<section class="phero"><img src="assets/img/estate.jpg" alt="">
<div class="wrap"><p class="eyebrow" style="color:#E3C46A">Our story</p><h1 data-si="අපේ කතාව">From the garden to your cup, fresh</h1>
<p>A family tea company from Sri Lanka, built on honest tea and a promise to share its success.</p></div></section>
<section class="band paper"><div class="wrap grid2">
<div class="reveal"><h2>Why packed at source matters</h2><p>Tea loses freshness every week it travels unpacked. Dilmah picks, packs and brands its tea in Sri Lanka, so the flavour in the cup is close to the flavour in the garden.</p><p>The brand was founded in 1988 by Merrill J. Fernando, who wanted Sri Lankan tea to be sold under a Sri Lankan name.</p></div>
<div class="photo reveal"><img src="assets/img/leaf.jpg" alt="Two leaves and a bud" loading="lazy" style="aspect-ratio:4/3"></div>
</div></section>
<section class="band"><div class="wrap">
<div class="head"><p class="eyebrow">Garden to cup</p><h2>Four steps, one island</h2></div>
<div class="steps">
<div class="reveal"><h3>Pluck</h3><p>Two leaves and a bud, picked by hand on Ceylon estates.</p></div>
<div class="reveal"><h3>Craft</h3><p>Withered, rolled and dried the same day for a bright cup.</p></div>
<div class="reveal"><h3>Pack</h3><p>Packed in Sri Lanka while fresh, not blended abroad.</p></div>
<div class="reveal"><h3>Share</h3><p>Part of every sale funds community and conservation work.</p></div>
</div></div></section>
<section class="band dark"><div class="wrap grid2">
<div class="reveal"><p class="eyebrow" style="color:#E3C46A">Business as a matter of human service</p><h2>15% of pre-tax profits, every year</h2>
<p>The MJF Foundation supports education, livelihoods and care for people with disabilities, while Dilmah Conservation protects Sri Lankan biodiversity.</p>
<a class="btn gold" href="https://www.dilmahtea.com" rel="noopener">Learn more on dilmahtea.com</a></div>
<div class="photo reveal"><img src="assets/img/dawn.jpg" alt="Tea hills at dawn" loading="lazy" style="aspect-ratio:16/10"></div>
</div></section>
'''
page('our-story.html', 'Dilmah Ceylon Tea Company | Our Story (student concept)',
     'The story of Dilmah, the family-owned Sri Lanka tea company that packs at source and shares 15% of pre-tax profits.', story)

# ---------- INSPIRATION ----------
insp = '''
<section class="phero"><img src="assets/img/brew.jpg" alt="">
<div class="wrap"><p class="eyebrow" style="color:#E3C46A">Tea inspiration</p><h1 data-si="තේ අදහස්">Recipes, rituals and good to know</h1></div></section>
<section class="band paper"><div class="wrap">
<div class="detail" id="kiri"><div class="photo reveal"><img src="assets/img/brew.jpg" alt="Teapot and a cup of tea" loading="lazy" style="aspect-ratio:4/3"></div>
<div class="reveal"><p class="tag">Recipe · Everyday tea</p><h2>The perfect family kiri thé</h2>
<ol><li>Boil fresh water and warm the pot.</li><li>Add one level teaspoon (2g) of Premium Leaf Tea per cup.</li><li>Brew for 3 to 4 minutes for a strong cup.</li><li>Strain, then add hot milk and sugar to taste.</li></ol>
<p class="si-line">උදේට පවුලටම රසවත් කිරි තේ.</p><a class="btn ghost" href="teas.html#everyday">Premium Leaf 400g</a></div></div>
<div class="detail" id="cinnamon"><div class="photo reveal"><img src="assets/img/ginger.jpg" alt="Two glasses of amber tea with ginger" loading="lazy" style="aspect-ratio:4/3"></div>
<div class="reveal"><p class="tag">Good to know · Wellness</p><h2>Cinnamon tea benefits, explained</h2>
<p>True cinnamon (Cinnamomum verum) grows in Sri Lanka and has a sweeter, gentler flavour than cassia, the cinnamon sold in most countries. Blended with ginger and cardamom, it makes a warming cup with no caffeine, so it suits late evenings too.</p>
<p style="font-size:.88rem;color:var(--soft)">This article is general information, not medical advice.</p><a class="btn ghost" href="teas.html#wellness">Cinnamon infusion</a></div></div>
<div class="detail" id="iced"><div class="photo reveal"><img src="assets/img/iced.jpg" alt="A tall glass of iced tea with lime" loading="lazy" style="aspect-ratio:4/3"></div>
<div class="reveal"><p class="tag">Recipe · Sharing</p><h2>Sunset iced tea for sharing</h2>
<ol><li>Brew 4 Sunset in Paradise bags in 500ml of water just off the boil for 3 minutes.</li><li>Add a spoon of honey while warm.</li><li>Pour over a jug of ice with lime slices and mint.</li></ol>
<a class="btn ghost" href="teas.html#evening">Sunset in Paradise</a></div></div>
</div></section>
'''
page('tea-inspiration.html', 'Cinnamon Tea Benefits and Ceylon Tea Recipes | Tea Inspiration (student concept)',
     'Make the perfect kiri the, learn about Ceylon cinnamon tea benefits and mix a Sunset in Paradise iced tea to share.', insp)

# ---------- WHERE TO BUY ----------
wtb = '''
<section class="phero"><img src="assets/img/dawn.jpg" alt="">
<div class="wrap"><p class="eyebrow" style="color:#E3C46A">Where to buy</p><h1 data-si="මිලදී ගැනීමට">Dilmah tea near you</h1>
<p>All three teas are sold in supermarkets across Sri Lanka. Prices below were checked in December 2026.</p></div></section>
<section class="band paper"><div class="wrap">
<div class="head"><h2>Supermarkets</h2><p>Look in the tea aisle of your nearest supermarket. A store finder linked to stockist data would sit here on the live site.</p></div>
<div class="stores">
<div class="store reveal"><h3>Glomark</h3><p>Premium Leaf 400g Rs 1,480 · Sunset in Paradise Rs 1,200 · Cinnamon infusion Rs 2,000 (price checked)</p></div>
<div class="store reveal"><h3>SPAR Sri Lanka</h3><p>Premium Leaf 400g Rs 1,480 (price checked)</p></div>
<div class="store reveal"><h3>Other supermarkets</h3><p>Ask at your local supermarket or grocery for the 400g family pack.</p></div>
<div class="store reveal"><h3>Official online shop</h3><p><a href="https://shop.dilmahtea.com" rel="noopener">shop.dilmahtea.com</a> for island-wide delivery.</p></div>
</div></div></section>
<section class="band"><div class="wrap grid2">
<div class="reveal"><h2>On the go?</h2><p>The mobile bar at the bottom of every page keeps teas, ideas and stores one tap away. On the live site, a WhatsApp opt-in would send new recipes and offers in Sinhala or English.</p></div>
<div class="photo reveal"><img src="assets/img/sachini.jpg" alt="" loading="lazy" style="aspect-ratio:1/1;max-width:360px;margin-left:auto"></div>
</div></section>
'''
page('where-to-buy.html', 'Dilmah Tea Near Me | Where to Buy in Sri Lanka (student concept)',
     'Where to buy Dilmah tea in Sri Lanka: supermarket prices for the 400g pack, Sunset in Paradise and the Cinnamon infusion, plus the official online shop.', wtb)

# ---------- CONTACT ----------
contact = '''
<section class="phero"><img src="assets/img/gifts.jpg" alt="">
<div class="wrap"><p class="eyebrow" style="color:#E3C46A">Contact</p><h1 data-si="සම්බන්ධ වන්න">Talk to us</h1>
<p>This is a student concept, so it has no contact form. For orders, gifting and questions, please use the official Dilmah channels.</p></div></section>
<section class="band paper"><div class="wrap grid3">
<div class="store reveal"><h3>Official website</h3><p><a href="https://www.dilmahtea.com" rel="noopener">dilmahtea.com</a></p></div>
<div class="store reveal"><h3>Online shop</h3><p><a href="https://shop.dilmahtea.com" rel="noopener">shop.dilmahtea.com</a></p></div>
<div class="store reveal"><h3>About this concept</h3><p>Built for the SLIM Diploma in Digital Marketing, Part II, by Shehan Welagedara.</p></div>
</div></section>
'''
page('contact.html', 'Dilmah Tea Shop and Contact (student concept)',
     'Contact routes for Dilmah tea orders and gifting, via the official website and online shop.', contact)

open(os.path.join(OUT, 'README.md'), 'w').write('# Tea Moments: Dilmah strategy concept\n\nAcademic concept site for the SLIM DDM I 2026 Part II assignment. Not affiliated with or endorsed by Dilmah Ceylon Tea Company PLC. Nothing is sold here. Regenerate with `python build.py`.\n')
print('built')
