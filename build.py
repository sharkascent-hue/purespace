#!/usr/bin/env python3
"""Builds the PureSpace Clearance Co. pages. Edit the details below, then run: python3 build.py"""
from pathlib import Path

# ---- Business details: change these once, rebuild, done ----
NAME = "PureSpace Clearance Co."
PHONE = "+44 7404 902028"
PHONE_LINK = "+447404902028"
EMAIL = "purespaceclearance@gmail.com"
AREA = "Leicester, Derby & Nottingham"
REGION = "the East Midlands"
PERMIT = ""   # Environment Agency waste carrier registration number (e.g. CBDU123456); shown in the footer when filled in
FORM_KEY = "c52013e3-495a-43c2-b0da-df26ef079170"  # Web3Forms access key (public by design; it only lets people send to your inbox)                      # waste collection permit number; shown in the footer when filled in
HOURS = "Mon to Sat, 8am to 6pm"

OUT = Path(__file__).parent
ARROW = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h12M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
LOGO = f'<a class="logo" href="index.html"><img src="img/logo-header.webp" alt="{NAME} home" width="270" height="95"></a>'
FOOT_LOGO = f'<img class="foot-logo" src="img/logo.webp" alt="{NAME}: house clearance, garden clearance, junk removal" width="500" height="199" loading="lazy">'
INTRO = '''<div class="intro" aria-hidden="true">
  <div class="intro-stage"><img class="intro-logo" src="img/logo.webp" alt=""><span class="intro-shine"></span></div>
  <div class="intro-bar"><i></i></div>
</div>'''

NAV = [("services.html", "Services"), ("our-work.html", "Our Work"), ("how-it-works.html", "How It Works"),
       ("pricing.html", "Pricing"), ("areas.html", "Areas"), ("about.html", "About"), ("faq.html", "FAQ")]

SERVICES = [
    dict(slug="house-clearance", name="House Clearance", short="Full or part clearances for homes, rentals and estates, room by room.",
         lead="Moving, selling, renovating or clearing a family home. We empty it room by room, carry everything out and leave it ready for whatever comes next.",
         img="front-during", alt="A PureSpace team member loading furniture from the front garden of a terraced house",
         pair=("room-before", "room-after", "a sitting room full of bags and clutter", "the same sitting room cleared", "345/258"),
         intro="A full house is a lot to face on your own. We bring the people, the van and the patience, and work through it at a pace that suits you. You point, we carry.",
         included=["Whole-house or single-room clearances", "Estate and bereavement clearances, handled with care", "End-of-tenancy and landlord clear-outs",
                   "Pre-sale and pre-renovation clearances", "Attics, box rooms and under-stairs storage", "Everything carried out, loaded and swept up after"],
         items=["Sofas and armchairs", "Beds and mattresses", "Wardrobes", "Carpets and flooring", "White goods", "TVs and electricals", "Books and bric-a-brac", "Bags and boxes", "Kitchen units"],
         faqs=[("Do I need to be there?", "Not for the whole job. Many customers meet us at the start to walk through what goes and what stays, then leave us to it. For estates and rentals we can collect and return keys by arrangement."),
               ("Can you set aside things we want to keep?", "Yes. Tell us before we start, or mark the items, and we will put them to one side. If we come across paperwork, photographs or valuables while clearing, we hold them for you."),
               ("How long does a house clearance take?", "A single room is usually a couple of hours. A full three-bed house is normally done in a day. We will give you a realistic time when we quote.")]),
    dict(slug="garden-clearance", name="Garden Clearance", short="Green waste, old sheds, rubble and everything that has piled up outside.",
         lead="Overgrown, overfilled or just overdue. We clear garden waste, yard rubbish, old sheds and outdoor junk and give you the space back.",
         img="yard-after", alt="A clean, empty brick-paved yard after a clearance",
         pair=("yard-before", "yard-after", "a yard with a large pile of timber, board and rubbish against the wall", "the same yard swept completely clear", "4/3"),
         intro="Gardens and yards collect things: cuttings that never made it to the bin, a shed that has seen better days, the leftovers of a building job. We lift the lot, including the awkward, heavy and muddy bits.",
         included=["Green waste: cuttings, branches, hedge trimmings, leaves", "Old sheds, fencing and decking taken down and removed", "Soil, rubble, slabs and bricks",
                   "Garden furniture, barbecues, trampolines and toys", "Side passages, yards and laneways", "Area swept and left tidy"],
         items=["Hedge cuttings", "Branches", "Grass and leaves", "Shed panels", "Fencing", "Decking", "Paving slabs", "Plant pots", "Garden furniture", "Trampolines"],
         faqs=[("Can you take down a shed as well as remove it?", "Yes. We dismantle sheds, fence panels, decking and play equipment and take all of it away. Let us know the rough size when you ask for a quote."),
               ("There is no side access. Is that a problem?", "No. We can carry waste through the house and will protect floors on the way. Mention it when you get in touch so we bring the right covers and enough hands."),
               ("Do you take soil and rubble?", "We do. It is heavy, so it is priced a little differently to light bulky waste. A photo of the pile is the quickest way to get an accurate price.")]),
    dict(slug="garage-shed-attic-clearance", name="Garage, Shed & Attic Clearance", short="The spaces where everything ends up. Emptied, sorted and swept.",
         lead="The places things go to be forgotten. We empty garages, sheds, attics and side passages so you can actually use them again.",
         img="side-after", alt="A clear side passage beside a house after a clearance",
         pair=("side-before", "side-after", "a side passage blocked with boxes, bags and old carpet", "the same side passage clear from gate to door", "3/4"),
         intro="Tight ladders, low rafters, narrow side gates. These are the awkward jobs, and they are the ones we do most often. We bring everything down or out safely and leave you with an empty, usable space.",
         included=["Attics cleared and carried down safely", "Garages and lock-ups emptied", "Garden sheds and outbuildings", "Side passages and bin stores",
                   "Old paint tins, tools and timber sorted for correct disposal", "Floors swept once we are done"],
         items=["Boxes and bags", "Old carpet and underlay", "Suitcases", "Christmas decorations", "Tools and timber", "Bikes", "Shelving and racking", "Paint tins", "Old toys"],
         faqs=[("Our attic only has a small hatch. Can you still clear it?", "Almost always. We are used to working through small hatches and on fold-down ladders. If something will not fit through whole, we break it down in the attic first."),
               ("Can you take half-used paint and old chemicals?", "Tell us what you have. Paint and similar items need to go to the right facility, so we price and handle them separately rather than mixing them with general waste."),
               ("I want to keep some of it. Can you help me sort?", "Yes. We can bring everything out so you can see it, then take only what you decide should go.")]),
    dict(slug="furniture-removal", name="Furniture & Bulky Item Removal", short="Sofas, beds, wardrobes and appliances collected from inside your home.",
         lead="One sofa or a houseful. We collect bulky furniture and appliances from wherever they are in your home, so you do not have to drag anything to the kerb.",
         img="front-after", alt="A tidy, empty front garden of a terraced house after furniture was collected",
         pair=("front-during", "front-after", "furniture and household items stacked in a front garden ready for loading", "the same front garden completely empty", "3/4"),
         intro="New sofa arriving and the old one has nowhere to go? We lift it from the room it is in, down the stairs and out the door. Two people, the right straps, no scuffed walls.",
         included=["Collection from any room, including upstairs", "Single items or several at once", "Fridges, freezers, washing machines and cookers",
                   "Dismantling of wardrobes and beds where needed", "Mattress collection", "Good-condition items passed on for reuse where we can"],
         items=["Sofas", "Armchairs", "Mattresses", "Bed frames", "Wardrobes", "Tables and chairs", "Fridges and freezers", "Washing machines", "Cookers", "Desks", "Pianos"],
         faqs=[("Is there a minimum load?", "No. We collect single items. If you have a few things to go, collecting them together works out better value than separate trips."),
               ("Do I need to bring it outside?", "No. Leave it where it is. We carry it out from inside your home, including from upstairs rooms and apartments."),
               ("What happens to furniture that is still in good condition?", "Where an item is clean and usable we try to pass it on for reuse rather than dispose of it. The rest is broken down and recycled where facilities allow.")]),
    dict(slug="commercial-clearance", name="Commercial & Builders Waste", short="Offices, shops, rentals and site waste cleared with minimal disruption.",
         lead="Office clear-outs, shop refits, landlord turnarounds and builders waste. Cleared quickly, at a time that keeps your business moving.",
         img="skip-load", alt="A full load of mixed timber and renovation waste ready to be taken away",
         pair=None,
         intro="When a job site is full of off-cuts or an office needs to be empty by Friday, you need a team that turns up, loads fast and leaves nothing behind. We work around your opening hours and your trades.",
         included=["Office furniture, desks, chairs and partitions", "Shop and unit strip-outs", "Renovation and builders waste: timber, plasterboard, tiles, rubble",
                   "Landlord and letting-agent turnarounds", "Out-of-hours and weekend collections by arrangement", "One-off or regular collections"],
         items=["Desks and chairs", "Filing cabinets", "Shelving", "Plasterboard", "Timber off-cuts", "Tiles", "Old kitchens", "Bathroom suites", "Flooring", "Packaging"],
         faqs=[("Can you clear outside business hours?", "Yes. Early mornings, evenings and weekends can all be arranged so customers and staff are not disturbed."),
               ("Do you take mixed builders waste?", "We do: timber, plasterboard, tiles, old units, packaging and rubble. Tell us roughly what is in the pile so we bring the right vehicle."),
               ("Can you provide paperwork for our records?", "Yes. Ask when you book and we will supply an invoice and a record of the collection for your files.")]),
]


def tel(cls="tel"):
    return f'<a class="{cls}" href="tel:{PHONE_LINK}">{PHONE}</a>'


def ba(before, after, alt_b, alt_a, ratio="4/3", labels=("Before", "After")):
    return f'''<div class="ba" style="--ratio:{ratio}">
  <img src="img/{after}.webp" alt="{labels[1]}: {alt_a}" loading="lazy">
  <div class="ba-top"><img src="img/{before}.webp" alt="{labels[0]}: {alt_b}" loading="lazy"></div>
  <span class="ba-tag l">{labels[0]}</span><span class="ba-tag r">{labels[1]}</span>
  <div class="ba-handle"></div>
  <input type="range" min="0" max="100" value="50" aria-label="Drag to compare {labels[0].lower()} and {labels[1].lower()}">
</div>'''


def cta(title="Tell us what needs to go.", text="Send a few photos or give us a call. You will get a clear, fixed quote with no obligation."):
    return f'''<section class="cta"><div class="wrap">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="btns"><a class="btn" href="contact.html">Get a free quote {ARROW}</a><a class="btn ghost" href="tel:{PHONE_LINK}">Call {PHONE}</a></div>
</div></section>'''


def head(title, lead, crumbs=(), buttons=True, eyebrow=""):
    trail = '<a href="index.html">Home</a>' + "".join(f'<span>/</span><a href="{h}">{t}</a>' for h, t in crumbs) + f'<span>/</span>{title}'
    b = f'<div class="btns"><a class="btn lime" href="contact.html">Get a free quote {ARROW}</a><a class="btn ghost" href="tel:{PHONE_LINK}">Call {PHONE}</a></div>' if buttons else ""
    e = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    return f'''<section class="page-head"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb">{trail}</nav>
  {e}<h1>{title}</h1><p class="lead">{lead}</p>{b}
</div></section>'''


def faq_items(pairs):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in pairs)


def page(file, title, desc, body, current=""):
    nav = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a></li>' for h, t in NAV)
    svc = "".join(f'<li><a href="{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
    permit = f"<span>Waste carrier licence: {PERMIT}</span>" if PERMIT else ""
    html = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/logo.webp">
<meta name="theme-color" content="#0b100c">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" as="image" href="img/logo.webp">
<script>try{{if(!sessionStorage.getItem("psIntro")&&!matchMedia("(prefers-reduced-motion: reduce)").matches){{document.documentElement.classList.add("intro-on");sessionStorage.setItem("psIntro","1")}}}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=2">
</head>
<body>
{INTRO}
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap bar">
  {LOGO}
  <nav class="nav" aria-label="Main"><ul>{nav}<li><a href="contact.html"{' aria-current="page"' if current == "contact.html" else ""}>Contact</a></li></ul></nav>
  {tel()}
  <a class="btn" href="contact.html">Free quote</a>
  <button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer"><div class="wrap">
  <div class="foot">
    <div><h3>{NAME}</h3><p class="blurb">House and garden clearance across Leicester, Derby and Nottingham. We lift it, load it and leave the place swept.</p></div>
    <div><h3>Services</h3><ul>{svc}</ul></div>
    <div><h3>Company</h3><ul><li><a href="our-work.html">Our Work</a></li><li><a href="how-it-works.html">How It Works</a></li><li><a href="pricing.html">Pricing</a></li><li><a href="areas.html">Areas We Cover</a></li><li><a href="about.html">About</a></li><li><a href="faq.html">FAQ</a></li></ul></div>
    <div><h3>Contact</h3><ul><li>{tel("")}</li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{HOURS}</li><li><a href="contact.html">Request a quote</a></li></ul></div>
  </div>
  <div class="foot-brand"><a href="index.html">{FOOT_LOGO}</a></div>
  <div class="legal"><span>&copy; <span id="y">2026</span> {NAME}</span>{permit}<a href="privacy.html">Privacy</a><a class="credit" href="https://almlabmarketing.com" target="_blank" rel="noopener">Website by <img src="https://almlabmarketing.com/almlab-credit.png" alt="AlmLab" width="306" height="116" loading="lazy"></a></div>
</div></footer>
<div class="mbar"><a href="tel:{PHONE_LINK}">Call us</a><a href="contact.html">Free quote</a></div>
<script src="main.js" defer></script>
</body>
</html>
'''
    (OUT / file).write_text(html, encoding="utf-8")


# ---------------- Home ----------------
rows = "".join(f'''<li><a href="{s["slug"]}.html"><span class="n">0{i}</span><div><h3>{s["name"]}</h3><p>{s["short"]}</p></div><span class="arrow">{ARROW}</span></a></li>'''
               for i, s in enumerate(SERVICES, 1))
page("index.html", f"{NAME} | House & Garden Clearance in {AREA}",
     f"Full house and garden clearance in {AREA}. PureSpace clears homes, gardens, garages, attics and bulky furniture, and leaves the space swept. Free quotes.",
     f'''<section class="hero dark"><div class="wrap hero-grid">
  <div>
    <p class="eyebrow">House &amp; garden clearance &middot; Leicester &middot; Derby &middot; Nottingham</p>
    <h1>Clutter out.<br><em>Pure space</em> back.</h1>
    <p class="lead">Full clearances for homes and gardens. We do the lifting, the loading and the sweeping up, and you get your space back the same day.</p>
    <div class="btns"><a class="btn lime" href="contact.html">Get a free quote {ARROW}</a><a class="btn ghost" href="tel:{PHONE_LINK}">Call {PHONE}</a></div>
    <ul class="ticks"><li>Free, fixed quotes</li><li>We do all the lifting</li><li>Left swept and tidy</li></ul>
  </div>
  <div class="hero-media">
    {ba("yard-before", "yard-after", "a yard with a large pile of timber, board and rubbish against the wall", "the same yard swept completely clear")}
    <p class="hint">Drag the handle to see the difference one collection makes.</p>
  </div>
</div></section>

<section class="section white"><div class="wrap">
  <div class="head"><p class="eyebrow">What we clear</p><h2>From one sofa to the whole house and the garden behind it.</h2></div>
  <ul class="rows">{rows}</ul>
</div></section>

<section class="section dark"><div class="wrap">
  <div class="head"><p class="eyebrow">How it works</p><h2>Three steps. No skip, no permit, no heavy lifting.</h2></div>
  <ol class="steps">
    <li><h3>Show us what has to go</h3><p>Send photos or call. We ask a few quick questions about access and what is in the load.</p></li>
    <li><h3>Get a fixed quote</h3><p>You get one clear price before we start. If you are happy, pick a day that suits.</p></li>
    <li><h3>We clear and sweep</h3><p>We carry everything out, load the van and leave the space clean and ready to use.</p></li>
  </ol>
  <p style="margin:2rem 0 0"><a class="more" href="how-it-works.html">See the full process {ARROW}</a></p>
</div></section>

<section class="section"><div class="wrap split narrow-media">
  <div>
    <p class="eyebrow">Our work</p>
    <h2>The best way to explain what we do is to show you.</h2>
    <p class="lead">A blocked side passage, cleared from gate to door in one visit. Have a look through more of our before-and-after jobs.</p>
    <p style="margin-top:2rem"><a class="btn" href="our-work.html">See our work {ARROW}</a></p>
  </div>
  {ba("side-before", "side-after", "a side passage blocked with boxes, bags and old carpet", "the same side passage clear from gate to door", "3/4")}
</div></section>
{cta()}''')

# ---------------- Services overview ----------------
cards = "".join(f'''<a class="card" href="{s["slug"]}.html"><div class="photo"><img src="img/{s["img"]}.webp" alt="{s["alt"]}" loading="lazy"></div>
<div class="card-body"><h3>{s["name"]}</h3><p>{s["short"]}</p><span class="more">Learn more {ARROW}</span></div></a>''' for s in SERVICES)
page("services.html", f"Clearance Services | {NAME}",
     f"House clearance, garden clearance, garage and attic clear-outs, furniture removal and commercial waste clearance in {AREA}.",
     head("Clearance services", "Whatever is in the way, inside or out, we take it. Pick the service closest to your job, or just tell us what you have and we will work out the rest.")
     + f'''<section class="section"><div class="wrap"><div class="cards">{cards}
  <div class="card plain" style="background:var(--forest);color:#fff;border-color:var(--forest)"><div class="card-body"><h3>Not sure which one fits?</h3><p style="color:#c6d6cf">Most jobs are a mix. Send a couple of photos and we will tell you exactly what it involves and what it costs.</p><a class="btn lime" style="margin-top:auto;align-self:flex-start" href="contact.html">Ask us {ARROW}</a></div></div>
</div></div></section>
<section class="section white"><div class="wrap split">
  <div><p class="eyebrow">Every job includes</p><h2>The same standard, whatever the size.</h2></div>
  <ul class="checks"><li>A fixed quote agreed before we lift anything</li><li>All labour, carrying and loading</li><li>Dismantling of furniture, sheds and fittings where needed</li><li>Loads sorted for reuse and recycling where facilities allow</li><li>The area swept and left tidy when we go</li></ul>
</div></section>''' + cta(), "services.html")

# ---------------- Service pages ----------------
for s in SERVICES:
    included = "".join(f"<li>{x}</li>" for x in s["included"])
    items = "".join(f"<li>{x}</li>" for x in s["items"])
    others = "".join(f'''<a class="card plain" href="{o["slug"]}.html"><div class="card-body"><h3>{o["name"]}</h3><p>{o["short"]}</p><span class="more">Learn more {ARROW}</span></div></a>'''
                     for o in SERVICES if o is not s)
    if s["pair"]:
        b, a, ab, aa, ratio = s["pair"]
        portrait = ratio == "3/4"
        proof = f'''<section class="section"><div class="wrap split{' narrow-media' if portrait else ''}">
  <div><p class="eyebrow">Before and after</p><h2>What a clearance actually looks like.</h2><p class="lead">A real job from start to finish. Drag the handle across the photo to compare.</p><p style="margin-top:1.5rem"><a class="more" href="our-work.html">More of our work {ARROW}</a></p></div>
  <div{' style="max-width:26rem"' if ratio == "345/258" else ''}>{ba(b, a, ab, aa, ratio)}</div>
</div></section>'''
    else:
        proof = ""
    page(f'{s["slug"]}.html', f'{s["name"]} in {AREA} | {NAME}', s["lead"],
         head(s["name"], s["lead"], [("services.html", "Services")], eyebrow="Leicester, Derby, Nottingham and surrounding areas")
         + f'''<section class="section white"><div class="wrap split flip">
  <div class="photo" style="aspect-ratio:4/3"><img src="img/{s["img"]}.webp" alt="{s["alt"]}"></div>
  <div><p class="eyebrow">What is included</p><h2>{s["name"]}, done properly.</h2><p>{s["intro"]}</p><ul class="checks">{included}</ul></div>
</div></section>
<section class="section"><div class="wrap">
  <div class="head"><p class="eyebrow">What we take</p><h2>Typical items on a job like this.</h2><p class="lead">Not on the list? It probably still goes. Just ask.</p></div>
  <ul class="chips">{items}</ul>
</div></section>
{proof}
<section class="section white"><div class="wrap">
  <div class="head"><p class="eyebrow">Good to know</p><h2>Questions we get about {s["name"].lower().replace("&", "and")}.</h2></div>
  <div class="faq">{faq_items(s["faqs"])}</div>
  <p style="margin:2rem 0 0"><a class="more" href="faq.html">All questions {ARROW}</a></p>
</div></section>
<section class="section"><div class="wrap">
  <div class="head"><p class="eyebrow">Other services</p><h2>More than one thing to clear?</h2></div>
  <div class="cards">{others}</div>
</div></section>''' + cta(f"Need a {s['name'].lower().replace('&', 'and')} quote?"), "services.html")

# ---------------- Our work ----------------
def fig(cls, inner, title, text):
    return f'<figure class="{cls}">{inner}<figcaption><b>{title}</b><span>{text}</span></figcaption></figure>'

page("our-work.html", f"Our Work: Before & After Clearances | {NAME}",
     f"Before and after photos of house, garden and yard clearances by {NAME} in {AREA}.",
     head("Our work", "Yards, front gardens, side passages and sitting rooms, before we arrived and after we left. Drag the handle on any photo to compare.", eyebrow="Before and after")
     + f'''<section class="section"><div class="wrap"><div class="gallery">
  {fig("g-wide", ba("yard-before", "yard-after", "a yard with a large pile of timber, board and rubbish against the wall", "the same yard swept completely clear", "2/1"), "A clearer yard", "Yard clearance. A pile of board, timber and packaging lifted and the paving swept.")}
  {fig("g-std", ba("side-before", "side-after", "a side passage blocked with boxes, bags and old carpet", "the same side passage clear from gate to door", "3/4"), "A clear way through", "Side passage clearance. Boxes, bags and old carpet gone.")}
  {fig("g-std", ba("front-during", "front-after", "furniture and household items stacked in a front garden ready for loading", "the same front garden completely empty", "3/4", ("During", "After")), "Room at the front", "House clearance. Furniture carried out, loaded and the garden left empty.")}
  <div class="g-std g-stack">{fig("", ba("room-before", "room-after", "a sitting room full of bags and clutter", "the same sitting room cleared", "345/258"), "A sitting room, back in use", "House clearance. Bags and clutter cleared so the room can be used again.")}
  {fig("", '<button class="zoom" aria-label="Enlarge photo"><img src="img/skip-load.webp" alt="A full load of mixed timber and renovation waste ready to be taken away" loading="lazy"></button>', "Mixed renovation waste", "Timber, board and rubble from a refit, loaded and ready to go.")}</div>
</div></div></section>
<dialog class="lightbox"><button aria-label="Close">&times;</button><img src="" alt=""></dialog>'''
     + cta("Your space could be next.", "Send us a photo of what you are looking at today and we will tell you what it takes to clear it."), "our-work.html")

# ---------------- How it works ----------------
page("how-it-works.html", f"How It Works | {NAME}",
     "How a PureSpace clearance works, from first photo to swept floor, and what we can and cannot take.",
     head("How it works", "No skip on the road, no permit, no weekend lost to trips to the recycling centre. Here is the whole process from first message to swept floor.")
     + f'''<section class="section"><div class="wrap">
  <ol class="steps light" style="--cols:2">
    <li><h3>Tell us what needs to go</h3><p>Call, email or use the quote form. Photos are the fastest route to an accurate price. Let us know about stairs, parking and anything heavy or unusual.</p></li>
    <li><h3>Get a clear, fixed quote</h3><p>We price the job on the size of the load, what is in it and how easy it is to get at. You get one figure, agreed before we start. For bigger clearances we will call out and look first.</p></li>
    <li><h3>Pick a day</h3><p>Choose a time that suits you. We will confirm the slot and let you know when we are on the way.</p></li>
    <li><h3>We clear, load and sweep</h3><p>We carry everything out from wherever it is, dismantle what needs dismantling, load the van and sweep up. You do not lift a thing.</p></li>
  </ol>
</div></section>
<section class="section white"><div class="wrap split" style="align-items:start">
  <div><p class="eyebrow">What we take</p><h2>Nearly everything.</h2><p class="lead" style="margin-bottom:1.5rem">Household, garden and renovation waste of almost every kind.</p>
    <ul class="chips"><li>Furniture</li><li>Mattresses</li><li>Appliances</li><li>Electricals</li><li>Carpets</li><li>Garden waste</li><li>Sheds and fencing</li><li>Timber</li><li>Rubble and soil</li><li>Kitchens and bathrooms</li><li>Bags and boxes</li><li>Bikes and toys</li><li>Office furniture</li></ul></div>
  <div><p class="eyebrow">What we cannot take</p><h2>A short list.</h2><p class="lead" style="margin-bottom:1.5rem">Some materials need a specialist. If you have any of these, tell us and we will point you in the right direction.</p>
    <ul class="chips no"><li>Asbestos</li><li>Gas cylinders</li><li>Clinical waste</li><li>Hazardous chemicals</li><li>Fuel and oil</li></ul></div>
</div></section>
<section class="section"><div class="wrap split">
  <div><p class="eyebrow">Where it goes</p><h2>Cleared from your home is not the end of the job.</h2></div>
  <div><p>What we collect is sorted, not just dumped. Usable items are passed on for reuse where we can, recyclable materials are separated, and what is left goes to authorised waste facilities.</p><p>Fly-tipping is a real problem and the householder can be held responsible for waste that is dumped. Whoever you use, ask how your waste will be disposed of.</p></div>
</div></section>''' + cta(), "how-it-works.html")

# ---------------- Pricing ----------------
page("pricing.html", f"Pricing & Quotes | {NAME}",
     "How PureSpace prices a clearance: by load size, type of waste and access. Free, fixed quotes with no obligation.",
     head("Pricing and quotes", "Every job is different, so we quote each one individually. The price we give you is the price you pay, and it costs nothing to ask.")
     + f'''<section class="section"><div class="wrap">
  <div class="head"><p class="eyebrow">Load guide</p><h2>You pay for the space your waste takes up.</h2><p class="lead">Not for a whole skip you only half fill. Use this as a rough guide to where your job sits.</p></div>
  <ul class="loads">
    <li><div class="meter"><i style="--w:10%"></i></div><h3>Single items</h3><p>A sofa, a mattress, a fridge or a couple of pieces of furniture.</p></li>
    <li><div class="meter"><i style="--w:25%"></i></div><h3>Quarter load</h3><p>A small room, a shed, or the contents of a box room or side passage.</p></li>
    <li><div class="meter"><i style="--w:50%"></i></div><h3>Half load</h3><p>A garage, an attic, or a couple of rooms of furniture.</p></li>
    <li><div class="meter"><i style="--w:100%"></i></div><h3>Full load</h3><p>A full van. Most of a small house or a large garden clearance.</p></li>
    <li><div class="meter"><i style="--w:100%"></i></div><h3>Multiple loads</h3><p>Whole-house, estate and commercial clearances, quoted as one job.</p></li>
  </ul>
</div></section>
<section class="section white"><div class="wrap split" style="align-items:start">
  <div><p class="eyebrow">What affects the price</p><h2>Four things.</h2>
    <ul class="checks"><li><span><b>Volume.</b> How much space the load takes in the van.</span></li><li><span><b>Type of waste.</b> Light bulky items cost less to dispose of than heavy rubble and soil.</span></li><li><span><b>Access.</b> Stairs, long carries and parking all affect how long a job takes.</span></li><li><span><b>Special items.</b> Mattresses, fridges and some electricals carry their own disposal charges at the facility.</span></li></ul></div>
  <div><p class="eyebrow">Always included</p><h2>No surprises.</h2>
    <ul class="checks"><li>Two-person team and all labour</li><li>Carrying from anywhere on the property</li><li>Dismantling where needed</li><li>Disposal and recycling charges</li><li>Sweep-up afterwards</li></ul></div>
</div></section>''' + cta("Want a figure?", "Send photos of what needs to go and we will come back with a fixed price."), "pricing.html")

# ---------------- Areas ----------------
def chips(*a):
    return '<ul class="chips">' + "".join(f"<li>{x}</li>" for x in a) + "</ul>"

page("areas.html", f"Areas We Cover | {NAME}",
     f"{NAME} covers Leicester, Derby, Nottingham and the surrounding towns of Leicestershire, Derbyshire and Nottinghamshire.",
     head("Areas we cover", "We clear homes and gardens across Leicester, Derby and Nottingham and the towns around them, and travel further across the East Midlands for larger jobs.")
     + f'''<section class="section"><div class="wrap"><div class="areas">
  <div><h3>Leicester &amp; Leicestershire</h3>{chips("Leicester city", "Oadby", "Wigston", "Blaby", "Braunstone", "Glenfield", "Birstall", "Syston", "Loughborough", "Hinckley", "Market Harborough", "Melton Mowbray")}</div>
  <div><h3>Derby &amp; Derbyshire</h3>{chips("Derby city", "Mickleover", "Littleover", "Allestree", "Chaddesden", "Spondon", "Alvaston", "Belper", "Ripley", "Ilkeston", "Long Eaton", "Swadlincote")}</div>
  <div><h3>Nottingham &amp; Nottinghamshire</h3>{chips("Nottingham city", "West Bridgford", "Beeston", "Arnold", "Carlton", "Hucknall", "Bulwell", "Clifton", "Mapperley", "Stapleford", "Bingham", "Mansfield")}</div>
</div></div></section>
<section class="section white"><div class="wrap split">
  <div><p class="eyebrow">Further afield</p><h2>Not on the list?</h2></div>
  <div><p class="lead">We cover most LE, DE and NG postcodes, and for full house and estate clearances we travel further across the East Midlands. If you do not see your area listed, send us your postcode and we will tell you straight away.</p></div>
</div></section>''' + cta("Is your area covered?", "Send us your postcode and what needs to go. We will confirm and quote in one reply."), "areas.html")

# ---------------- About ----------------
page("about.html", f"About | {NAME}",
     f"{NAME} is a local house and garden clearance team covering Leicester, Derby and Nottingham. Find out how we work.",
     head("About PureSpace", f"We are a local clearance team working in homes and gardens across Leicester, Derby and Nottingham. The name is the job: you should be left with nothing but clean, usable space.", buttons=False)
     + f'''<section class="section"><div class="wrap split">
  <div><p class="eyebrow">Why we do it</p><h2>Clutter is heavier than it looks.</h2>
    <p>A full attic, a garden you have stopped looking at, a house that has to be emptied after a loss. These jobs sit on people's minds for months, because they are hard to face and harder to do alone.</p>
    <p>We started PureSpace to make them simple. One call, one fair price, one visit, and the thing you have been putting off is done. We treat every home the way we would want ours treated: carefully, quietly and with respect for what is in it.</p></div>
  <div class="photo" style="aspect-ratio:3/4;max-width:26rem;justify-self:center"><img src="img/front-during.webp" alt="A PureSpace team member in a hi-vis vest loading furniture outside a house" loading="lazy"></div>
</div></section>
<section class="section dark"><div class="wrap">
  <div class="head"><p class="eyebrow">What you can expect</p><h2>Four promises we work to on every job.</h2></div>
  <ol class="steps" style="--cols:4">
    <li><h3>We turn up</h3><p>On the day and at the time we agreed. If anything changes, you hear from us first.</p></li>
    <li><h3>The price is the price</h3><p>Agreed before we start. No extras added at the door.</p></li>
    <li><h3>Care in your home</h3><p>Floors and walls protected, keepsakes set aside, neighbours not disturbed.</p></li>
    <li><h3>Proper disposal</h3><p>Sorted for reuse and recycling, with the rest going to authorised facilities.</p></li>
  </ol>
</div></section>
<section class="section"><div class="wrap split">
  <div><p class="eyebrow">Who we work with</p><h2>Homeowners, families, landlords and trades.</h2></div>
  <ul class="checks"><li>Homeowners clearing out before a move or renovation</li><li>Families dealing with a relative's home</li><li>Landlords and letting agents between tenancies</li><li>Estate agents preparing a property for sale</li><li>Builders and trades who need a site cleared</li></ul>
</div></section>''' + cta(), "about.html")

# ---------------- FAQ ----------------
page("faq.html", f"Frequently Asked Questions | {NAME}",
     "Answers to common questions about house and garden clearance: booking, pricing, what we take and how waste is disposed of.",
     head("Questions, answered", "The things people ask us most. If yours is not here, call or send a message and we will answer it directly.", buttons=False)
     + f'''<section class="section"><div class="wrap"><div class="faq">
  <h2>Booking</h2>
  {faq_items([("How quickly can you come?", "It depends on how busy the week is, but we can often collect within a few days and sometimes sooner. If your job is urgent, call us and we will tell you honestly what we can do."),
              ("Do I need to be home?", "Not always. As long as we can get at the items and we have agreed what is going, we can work without you there. For clearances inside the house, most people meet us at the start."),
              ("Do I need to move anything outside first?", "No. We collect from wherever the items are: upstairs, in the attic, at the end of the garden. That is part of the service.")])}
  <h2>Pricing</h2>
  {faq_items([("How do you work out the price?", "By how much space your waste takes up in the van, what kind of waste it is and how easy it is to reach. See our <a href='pricing.html'>pricing page</a> for a guide."),
              ("Is the quote free?", "Yes, and there is no obligation. For most jobs we can quote from photos. For large clearances we will call out to look."),
              ("Will the price change on the day?", "Not if the job is what we quoted for. If there is more to take than we were shown, we will agree any change with you before we load it.")])}
  <h2>What we take</h2>
  {faq_items([("Is there anything you cannot take?", "Asbestos, gas cylinders, clinical waste, fuel and hazardous chemicals need specialist handling. Tell us if you have any and we will advise."),
              ("Do you take fridges, TVs and mattresses?", "Yes. These go to the correct recycling streams, which carry their own charges, so let us know how many you have when you ask for a quote."),
              ("Is this better than hiring a skip?", "For most households, yes. There is no permit, nothing sitting on the road, no loading it yourself, and you only pay for what you actually have. We are usually in and out the same day.")])}
  <h2>Disposal</h2>
  {faq_items([("Where does my waste go?", "Loads are sorted. Usable items are passed on for reuse where we can, recyclable materials are separated, and the remainder goes to authorised waste facilities."),
              ("Can I get a receipt?", "Yes. Just ask and we will give you an invoice and a record of the collection.")])}
</div></div></section>''' + cta("Still have a question?", "Call or message us. A real person will answer."), "faq.html")

# ---------------- Contact ----------------
opts = "".join(f"<option>{s['name']}</option>" for s in SERVICES)
page("contact.html", f"Contact & Free Quote | {NAME}",
     f"Get a free, fixed quote for a house or garden clearance in {AREA}. Call {NAME} or send your details and photos.",
     head("Get a free quote", "Tell us what needs to go and where it is. Photos help us give you an accurate price first time.", buttons=False)
     + f'''<section class="section"><div class="wrap contact-grid">
  <form class="quote" action="https://api.web3forms.com/submit" method="POST">
    <input type="hidden" name="access_key" value="{FORM_KEY}">
    <input type="hidden" name="subject" value="New quote request from the PureSpace website">
    <input type="hidden" name="from_name" value="PureSpace website">
    <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <label>Your name<input type="text" name="name" autocomplete="name" required></label>
    <label>Phone<input type="tel" name="Phone" autocomplete="tel" required></label>
    <label>Email<input type="email" name="email" autocomplete="email" required></label>
    <label>Town or postcode<input type="text" name="Area" autocomplete="postal-code" required></label>
    <label class="full">What do you need cleared?<select name="Service"><option>House &amp; garden clearance</option>{opts}<option>Something else</option></select></label>
    <label class="full">Tell us about the job <small>What is there, roughly how much, and any stairs or access issues.</small><textarea name="Details" required></textarea></label>
    <div class="full btns" style="align-items:center"><button class="btn" type="submit">Send my request {ARROW}</button></div>
    <p class="form-note full" role="status">We usually reply the same day. Photos help: you can send them once we reply.</p>
  </form>
  <dl class="info-list">
    <div><dt>Call</dt><dd>{tel("")}<small>{HOURS}</small></dd></div>
    <div><dt>Email</dt><dd><a href="mailto:{EMAIL}" style="font-size:1.0625rem;word-break:break-word">{EMAIL}</a><small>Attach photos for the quickest quote.</small></dd></div>
    <div><dt>Area</dt><dd>Leicester, Derby &amp; Nottingham<small><a href="areas.html">See the areas we cover</a></small></dd></div>
    <div><dt>What happens next</dt><dd><small style="margin:0">We reply with any questions and a fixed price. If you are happy, we agree a day and come and clear it.</small></dd></div>
  </dl>
</div></section>''', "contact.html")

# ---------------- Privacy ----------------
page("privacy.html", f"Privacy | {NAME}", f"How {NAME} handles the details you send us.",
     head("Privacy", "A short, plain explanation of what we do with the details you send us.", buttons=False)
     + f'''<section class="section"><div class="wrap prose">
  <h2 style="margin-top:0">What we collect</h2><p>When you ask for a quote we receive the details you give us: your name, phone number, email address, the town or postcode of the job, and any description or photos you send.</p>
  <h2>What we use it for</h2><p>Only to quote for, arrange and carry out your clearance, and to keep the records a business is required to keep. We do not sell your details or use them for marketing without asking you first.</p>
  <h2>How long we keep it</h2><p>If you do not go ahead, we delete your enquiry once it is no longer needed. If you become a customer, we keep job and invoice records for as long as the law requires.</p>
  <h2>This website</h2><p>This site does not set tracking or advertising cookies. Fonts are loaded from Google Fonts, which means your browser makes a request to Google when a page loads.</p>
  <h2>Your rights</h2><p>You can ask to see, correct or delete the details we hold about you at any time. Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>''')

print("Built", len(list(OUT.glob("*.html"))), "pages")
