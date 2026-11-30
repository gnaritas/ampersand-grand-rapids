#!/usr/bin/env python3
"""Ampersand (Grand Rapids MI) — page generator.
Builds every public/*.html + style.css + sitemap.xml + robots.txt from the
fact set in grounding.json; unsourced details (phone, weekly hours, prices,
product brands, social pages) are omitted. Design is site-specific:
letterpress ink-and-paper identity (serif headline, viridian plate accent),
deliberately unlike sibling lane sites. Deterministic.
Run: python3 build_pages.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
os.makedirs(PUB, exist_ok=True)

SLUG = "ampersand-grand-rapids"
ORIGIN = "https://" + SLUG + "-demo.up.railway.app"
BUILT = "2026-11-30"

NAME = "Ampersand"
ADDR1 = "943 Fulton Street East"
ADDR_FOOT = "943 Fulton St. E"
CITYST = "Grand Rapids, MI"
ZIP = "49503"
ADDR_FULL = ADDR1 + ", " + CITYST + " " + ZIP
GEO_LAT, GEO_LON = 42.962709, -85.647119
EMAIL = "hello" + "@" + "papillonstationery.com"
MAP_Q = "943+Fulton+St+E,+Grand+Rapids,+MI+49503"
MAP_EMBED = "https://www.google.com/maps?q=" + MAP_Q + "&output=embed"
MAP_LINK = "https://www.google.com/maps?q=" + MAP_Q
OPEN_LINE = "Saturday, November 28"
LEDE_GOODS = ("pens, planners and other paper goods gathered from makers around "
              "the world")

assert "49503" in ADDR_FULL

# ---------------------------------------------------------------- JSON-LD
def ld_store():
    return {
        "@context": "https://schema.org", "@type": "Store",
        "@id": ORIGIN + "/#store",
        "name": NAME + " Stationery", "alternateName": "Ampersand GR",
        "url": ORIGIN + "/",
        "image": ORIGIN + "/og.png",
        "description": ("A new stationery shop at " + ADDR1 + ", " + CITYST +
                        " — " + LEDE_GOODS + ", printed goods made in-house on "
                        "a 1922 letterpress. Opened " + OPEN_LINE + ", 2026."),
        "address": {"@type": "PostalAddress", "streetAddress": ADDR1,
                    "addressLocality": "Grand Rapids", "addressRegion": "MI",
                    "postalCode": ZIP, "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": GEO_LAT, "longitude": GEO_LON},
        "hasMap": MAP_LINK,
    }

def ld_faq():
    qa = [
        ("When did Ampersand open?",
         "Ampersand opened with a grand opening on " + OPEN_LINE +
         ", 2026, from 9 a.m. to 6 p.m., at " + ADDR_FULL + "."),
        ("Where is Ampersand located?",
         ADDR_FULL + " — on Fulton Street East in Grand Rapids."),
        ("What does Ampersand sell?",
         "An array of pens, planners and other products from around the "
         "world, plus goods printed in the shop on a 1922 letterpress that "
         "makes ten to twenty percent of what's on the shelves."),
        ("Can I ask about having something printed?",
         "Yes — send a note through the contact form or email " + EMAIL +
         ". The 1922 press is in the shop and runs, so tell us what you have "
         "in mind and we'll tell you whether it can be pressed here."),
        ("How do I reach the shop?",
         "Email " + EMAIL + " or use the contact form — the owners answer "
         "email directly, and it's how they take appointment requests."),
    ]
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}}
                          for q, a in qa]}

def ld_service(name, stype, desc, path):
    return {
        "@context": "https://schema.org", "@type": "Service",
        "name": name, "serviceType": stype, "description": desc,
        "url": ORIGIN + path,
        "provider": {"@type": "Store", "name": NAME + " Stationery",
                     "address": {"@type": "PostalAddress",
                                 "streetAddress": ADDR1,
                                 "addressLocality": "Grand Rapids",
                                 "addressRegion": "MI", "postalCode": ZIP,
                                 "addressCountry": "US"}},
        "areaServed": {"@type": "City", "name": "Grand Rapids"},
    }

def ld_crumb(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                 "name": n, "item": ORIGIN + "/" + p}
                                for i, (n, p) in enumerate(trail)] + []}

# ---------------------------------------------------------------- page shell
NAV = [("Inside", "/shop-and-press"), ("Writing Goods", "/writing-goods"),
       ("The Press", "/letterpress"), ("Our Story", "/the-story"),
       ("Contact", "/contact")]

def head(title, desc, path, extra_ld=()):
    ld = "\n".join(
        '<script type="application/ld+json">\n'
        + json.dumps(x, indent=1, ensure_ascii=False)
        + '\n</script>' for x in extra_ld)
    return (
        '<!doctype html>\n'
        '<!-- BUILT-' + BUILT + ' -->\n'
        '<html lang="en">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>' + title + '</title>\n'
        '<meta name="description" content="' + desc + '">\n'
        '<meta name="robots" content="noindex, nofollow">\n'
        '<link rel="canonical" href="' + ORIGIN + path + '">\n'
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
        '<meta property="og:type" content="website">\n'
        '<meta property="og:title" content="' + title + '">\n'
        '<meta property="og:description" content="' + desc + '">\n'
        '<meta property="og:url" content="' + ORIGIN + path + '">\n'
        '<meta property="og:image" content="' + ORIGIN + '/og.png">\n'
        '<meta property="og:site_name" content="' + NAME + '">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<link rel="stylesheet" href="/style.css">\n'
        + ld + '\n</head>\n<body>\n'
        '<a class="skip" href="#main">Skip to content</a>\n'
        '<header class="topbar">\n'
        '  <a class="word" href="/"><span class="amp">&amp;</span>Ampersand</a>\n'
        '  <nav aria-label="Main">\n    '
        + '\n    '.join(
            ('<a class="on" href="' + p + '">' + n + '</a>' if path == p
             else '<a href="' + p + '">' + n + '</a>')
            for n, p in NAV)
        + '\n  </nav>\n</header>\n<main id="main">\n')

FOOTER = (
    '</main>\n'
    '<footer>\n'
    '  <div class="fgrid">\n'
    '    <div class="fbrand"><span class="word"><span class="amp">&amp;</span>Ampersand</span>'
    '<p>A stationery shop with a working 1922 letterpress — ' + LEDE_GOODS +
    ', pressed and chosen for Fulton Street East.</p></div>\n'
    '    <div><h3>Find us</h3><address>' + ADDR_FULL + '</address>'
    '<p><a href="' + MAP_LINK + '">Get directions</a></p></div>\n'
    '    <div><h3>Talk to us</h3><p><a href="mailto:' + EMAIL + '">' + EMAIL + '</a></p>'
    '<p>Email us to set up an appointment.</p></div>\n'
    '    <div><h3>In the shop</h3><p><a href="/writing-goods">Writing goods</a><br>'
    '<a href="/letterpress">The 1922 press</a><br>'
    '<a href="/the-story">Our story</a></p></div>\n'
    '  </div>\n'
    '  <div class="footline"><span>© 2026 ' + NAME + ' · ' + ADDR_FOOT + ', ' + CITYST + ' ' + ZIP + '</span>'
    '<span><a href="/privacy">Privacy</a></span></div>\n'
    '</footer>\n</body>\n</html>\n')

def page(path, title, desc, body, lds=()):
    html = head(title, desc, path, lds) + body + FOOTER
    with open(os.path.join(PUB, path.strip("/") + ".html" if path != "/" else "index.html"),
              "w", encoding="utf-8") as f:
        f.write(html)

CTA = ('<section class="ctaband"><div class="wrap narrow">\n'
       '  <p class="ctat">Come see the press run, or send us a note.</p>\n'
       '  <p class="ctas"><a class="btn" href="/shop-and-press">See what’s inside</a> '
       '<a class="btn ghost" href="/contact">Contact the shop</a></p>\n'
       '</div></section>')

# ---------------------------------------------------------------- index
index_body = (
    '<section class="hero"><div class="wrap">\n'
    '  <span class="watermark" aria-hidden="true">&amp;</span>\n'
    '  <p class="kicker">Stationery · Letterpress · Fulton Street East · Grand Rapids</p>\n'
    '  <h1>Pens, planners, and a working 1922 printing press.</h1>\n'
    '  <p class="lede">Ampersand is the new stationery shop at ' + ADDR1 + '. '
    'We opened ' + OPEN_LINE + ' with ' + LEDE_GOODS + ' — and a 1,500-pound '
    'printing press behind the counter that makes our own goods.</p>\n'
    '  <p class="btnrow"><a class="btn" href="/shop-and-press">See what’s inside</a> '
    '<a class="btn ghost" href="' + MAP_LINK + '">Get directions</a></p>\n'
    '  <p class="datechip">Opened ' + OPEN_LINE + ', 2026</p>\n'
    '</div></section>\n'
    '<section class="board"><div class="wrap cards">\n'
    '  <a class="card" href="/writing-goods"><h2>Writing Goods</h2>'
    '<p>An array of pens, planners and other paper goods gathered from around '
    'the world.</p><span class="chiprow"><span class="chip">Pens</span>'
    '<span class="chip">Planners</span><span class="chip">Paper goods</span></span>'
    '<span class="more">Browse the shelves →</span></a>\n'
    '  <a class="card" href="/letterpress"><h2>The 1922 Press</h2>'
    '<p>1,500 pounds, built in 1922, still running — it makes 10 to 20 percent '
    'of everything on our shelves.</p><span class="more">See the press →</span></a>\n'
    '  <a class="card" href="/the-story"><h2>Our Story</h2>'
    '<p>Lorilyn and Vernon Wiering found the space a couple of weeks ago and '
    'opened for Small Business Saturday — “rough and ready because we wanted '
    'to be here for the holiday.”</p><span class="more">Read the story →</span></a>\n'
    '</div></section>\n'
    '<section class="strip"><div class="wrap narrow">\n'
    '  <p class="big">“This neighborhood is a really special, special place. '
    'We have received just the warmest welcome.”</p>\n'
    '  <p class="attr">— Lorilyn Wiering, co-owner</p>\n'
    '</div></section>\n'
    '<section class="opening"><div class="wrap split">\n'
    '  <div>\n    <p class="kicker dark">Find the shop</p>\n'
    '  <h2>New on Fulton Street East</h2>\n'
    '  <p>' + ADDR_FULL + '. The grand opening ran ' + OPEN_LINE + ' from 9 a.m. '
    'to 6 p.m. — the Small Business Saturday after Black Friday. For a visit or an '
    'appointment, email us or send a note — <a href="/contact">we answer every one</a>.</p>\n'
    '  <p class="btnrow"><a class="btn" href="' + MAP_LINK + '">Open in Maps</a> '
    '<a class="btn ghost dark" href="/contact">Contact us</a></p>\n'
    '  </div>\n'
    '  <div class="mapwrap"><iframe title="Map to ' + NAME + ', ' + ADDR_FULL + '" '
    'src="' + MAP_EMBED + '" referrerpolicy="no-referrer-when-downgrade" '
    'allow="maps:sdk *"></iframe></div>\n'
    '</div></section>\n'
    + CTA)

page("/", "Ampersand — Stationery Shop &amp; Letterpress, Grand Rapids MI",
     "Ampersand, opened " + OPEN_LINE + ", 2026 at " + ADDR_FULL +
     ": pens, planners and paper goods from around the world, plus goods printed "
     "in-shop on a working 1922 letterpress.",
     index_body, [ld_store(), ld_faq()])

# ---------------------------------------------------------------- hub
hub_body = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="kicker">What’s inside</p>\n'
    '  <h1>A Shop and a Press</h1>\n'
    '  <p class="lede">Two things live at ' + ADDR1 + ': shelves full of '
    'writing goods from around the world, and a printing press that has been '
    'running since 1922.</p>\n'
    '</div></section>\n'
    '<section class="menusec"><div class="wrap">\n'
    '  <div class="menuboard">\n'
    '    <h2>The shelves</h2>\n'
    '    <p class="secnote">' + LEDE_GOODS + ' — pens, planners and other paper '
    'goods, chosen for this shop.</p>\n'
    '    <p class="seccta"><a class="txtny" href="/writing-goods">Writing goods '
    'details →</a></p>\n'
    '  </div>\n'
    '  <div class="menuboard">\n'
    '    <h2>The press</h2>\n'
    '    <p class="secnote">A 1,500-pound press built in 1922, running in the '
    'shop, printing 10 to 20 percent of what we sell.</p>\n'
    '    <p class="seccta"><a class="txtny" href="/letterpress">The 1922 press '
    '→</a></p>\n'
    '  </div>\n'
    '  <div class="menuboard">\n'
    '    <h2>Set a time</h2>\n'
    '    <p class="secnote">Email us to set up an appointment — it’s how the '
    'owners take visit requests, gift lists, and press questions.</p>\n'
    '    <p class="seccta"><a class="txtny" href="/contact">Contact &amp; '
    'directions →</a></p>\n'
    '  </div>\n'
    '</div></section>\n'
    + CTA)

page("/shop-and-press", "What’s Inside — Ampersand, Grand Rapids MI",
     "Inside Ampersand on Fulton Street East, Grand Rapids: writing goods from "
     "around the world, a working 1922 letterpress, and appointments by email.",
     hub_body, [ld_crumb([("Home", ""), ("Inside", "shop-and-press")])])

# ---------------------------------------------------------------- writing goods
wg_body = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="kicker">The shelves</p>\n'
    '  <h1>Pens, Planners &amp; Paper Goods</h1>\n'
    '  <p class="lede">An array of pens, planners and other products gathered '
    'from around the world — the kind of goods worth writing home about.</p>\n'
    '</div></section>\n'
    '<section class="menusec"><div class="wrap">\n'
    '  <div class="menuboard wide">\n'
    '    <h2>Chosen for the desk</h2>\n'
    '    <p>Ampersand carries ' + LEDE_GOODS + '. Pens to actually write with, '
    'planners to keep a year in, and paper goods for the letters, lists and '
    'notes still better by hand.</p>\n'
    '    <p>And part of what’s on the shelves was made here — printed in the '
    'shop on our 1922 press.</p>\n'
    '    <ul class="factlist">\n'
    '      <li><span>Origins</span><b>Goods gathered from around the world</b></li>\n'
    '      <li><span>Made in-shop</span><b>10–20% printed on our 1922 press</b></li>\n'
    '      <li><span>New address</span><b>943 Fulton St. E — opened Nov 28, 2026</b></li>\n'
    '    </ul>\n'
    '    <p class="secnote">Looking for something specific? <a href="/contact">Email '
    'us</a> and tell us what you write with.</p>\n'
    '  </div>\n'
    '</div></section>\n'
    + CTA)

page("/writing-goods", "Pens, Planners &amp; Paper Goods — Ampersand, Grand Rapids MI",
     "Pens, planners and other paper goods from around the world at Ampersand, "
     "a new stationery shop at " + ADDR_FULL + " — opened " + OPEN_LINE + ", 2026.",
     wg_body, [ld_service("Writing Goods", "Stationery & writing goods",
                          "Pens, planners and other paper goods gathered from around the world.",
                          "/writing-goods"),
               ld_crumb([("Home", ""), ("Inside", "shop-and-press"),
                         ("Writing Goods", "writing-goods")])])

# ---------------------------------------------------------------- letterpress
lp_body = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="kicker">Behind the counter</p>\n'
    '  <h1>Letterpress Printing, Pressed in the Shop</h1>\n'
    '  <p class="lede">In the middle of the shop stands a printing press built '
    'in 1922. It weighs 1,500 pounds, it still runs, and it makes 10 to 20 '
    'percent of everything Ampersand sells.</p>\n'
    '</div></section>\n'
    '<section class="story"><div class="wrap narrow">\n'
    '  <blockquote>“This was like the workhorse of a lot of small print shops '
    'in the 1900s. If you wanted business cards, they’d set the type and make '
    'your business cards. Or if you wanted a menu for a restaurant, it would '
    'be printed on a machine like this.” <cite>— Vernon Wiering, co-owner</cite></blockquote>\n'
    '  <p>That is exactly the work this shop was built for: small runs, real '
    'type, ink pressed into paper. Part of what you find on our shelves comes '
    'off this press, in this shop.</p>\n'
    '  <p>Thinking about having something printed? <a href="/contact">Send us '
    'a note</a> — tell us what you have in mind, and we’ll tell you whether it '
    'can be pressed here.</p>\n'
    '</div></section>\n'
    + CTA)

page("/letterpress", "Letterpress Printing on a 1922 Press — Ampersand, Grand Rapids MI",
     "A working 1,500-pound press built in 1922 sits inside Ampersand stationery "
     "at " + ADDR_FULL + " and prints 10–20% of the shop's goods.",
     lp_body, [ld_service("Letterpress Printing", "Letterpress printing",
                          "Small-run letterpress printing on a 1922 press, made in the shop at " + ADDR_FULL + ".",
                          "/letterpress"),
               ld_crumb([("Home", ""), ("Inside", "shop-and-press"),
                         ("The Press", "letterpress")])])

# ---------------------------------------------------------------- story
story_body = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="kicker">Our story</p>\n'
    '  <h1>Rough, Ready, and Here for the Holiday</h1>\n'
    '  <p class="lede">Ampersand is the stationery shop of Lorilyn and Vernon '
    'Wiering — husband and wife, one new address on Fulton Street East, and one '
    'very old press.</p>\n'
    '</div></section>\n'
    '<section class="story"><div class="wrap narrow">\n'
    '  <p>The shop went up fast. The couple moved into ' + ADDR1 + ' only weeks '
    'before opening, and chose Small Business Saturday — the day after Black '
    'Friday — for the grand opening.</p>\n'
    '  <blockquote>“We didn’t get into this space until just a couple weeks '
    'ago, and our philosophy has just been rough and ready because we wanted '
    'to be here for the holiday.” <cite>— Lorilyn Wiering</cite></blockquote>\n'
    '  <p>The heart of the shop is a printing press from 1922 — 1,500 pounds, '
    'still operational, the kind of machine that kept small print shops going '
    'through the 1900s. Today it sets type for business cards and menus the '
    'old way, and it makes ten to twenty percent of everything sold at the '
    'counter.</p>\n'
    '  <p>Around it: an array of pens, planners and other products from around '
    'the world, chosen for people who still write things down.</p>\n'
    '  <blockquote>“This neighborhood is a really special, special place. We '
    'have received just the warmest welcome. We couldn’t be more pleased.” '
    '<cite>— Lorilyn Wiering</cite></blockquote>\n'
    '  <p>The shop’s location will shift next door in the future — but for now '
    'it is ' + ADDR_FULL + ', and the press is running. Questions about the '
    'shop or the press? <a href="/contact">Email us</a>.</p>\n'
    '</div></section>\n'
    + CTA)

page("/the-story", "Our Story — Ampersand, Grand Rapids MI",
     "Lorilyn and Vernon Wiering opened Ampersand stationery on Fulton Street "
     "East, Grand Rapids on Small Business Saturday, November 28, 2026 — built "
     "around a working 1922 letterpress.",
     story_body, [ld_crumb([("Home", ""), ("Our Story", "the-story")])])

# ---------------------------------------------------------------- contact
contact_body = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="kicker">Talk to the shop</p>\n'
    '  <h1>Contact &amp; Directions</h1>\n'
    '  <p class="lede">Ampersand opened ' + OPEN_LINE + ', 2026 at ' + ADDR_FULL +
    '. Email reaches us best — it’s how we take appointment requests.</p>\n'
    '</div></section>\n'
    '<section class="contactsec"><div class="wrap split">\n'
    '  <form class="cform" method="post" action="/contact">\n'
    '    <label for="f-name">Your name</label>\n'
    '    <input id="f-name" name="name" maxlength="120" required>\n'
    '    <label for="f-contact">Email or phone</label>\n'
    '    <input id="f-contact" name="contact" maxlength="160" required>\n'
    '    <label for="f-msg">Message</label>\n'
    '    <textarea id="f-msg" name="message" rows="6" required placeholder="Visit appointment, gift list, printing question…"></textarea>\n'
    '    <p><button class="btn" type="submit">Send it</button></p>\n'
    '  </form>\n'
    '  <div class="findus">\n'
    '    <h2>Find the shop</h2>\n'
    '    <address>' + ADDR_FULL + '</address>\n'
    '    <p><a class="txtny" href="' + MAP_LINK + '">Open in Google Maps →</a></p>\n'
    '    <h2>Best reached by email</h2>\n'
    '    <p><a href="mailto:' + EMAIL + '">' + EMAIL + '</a></p>\n'
    '    <p>Email us directly to set up an appointment.</p>\n'
    '  </div>\n'
    '</div></section>\n'
    '<section class="openmap"><div class="wrap mapwrap tall">\n'
    '  <iframe title="Map to ' + NAME + ', ' + ADDR_FULL + '" src="' + MAP_EMBED + '" '
    'referrerpolicy="no-referrer-when-downgrade" allow="maps:sdk *"></iframe>\n'
    '</div></section>\n')

page("/contact", "Contact &amp; Directions — Ampersand, Grand Rapids MI",
     "Contact Ampersand — " + ADDR_FULL + ". Email " + EMAIL +
     ", send the form, or find us on Fulton Street East in Grand Rapids.",
     contact_body, [ld_crumb([("Home", ""), ("Contact", "contact")])])

# ---------------------------------------------------------------- privacy
privacy_body = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="kicker">House rules</p>\n'
    '  <h1>Privacy</h1>\n'
    '</div></section>\n'
    '<section class="prose"><div class="wrap narrow">\n'
    '  <p>This site collects as little as possible. Here is everything it does.</p>\n'
    '  <h2>The contact form</h2>\n'
    '  <p>What you type into the form — your name, your email or phone, and '
    'your message — is delivered straight to the shop inbox at ' + EMAIL +
    ' so a human can answer you. It is used for nothing else.</p>\n'
    '  <h2>No cookies, no trackers</h2>\n'
    '  <p>This site sets no cookies and loads no third-party analytics or '
    'advertising scripts. The on-screen map is a standard Google Maps embed; '
    'while it is visible, Google may set its own cookies under its own policy.</p>\n'
    '  <h2>Questions</h2>\n'
    '  <p>Email <a href="mailto:' + EMAIL + '">' + EMAIL + '</a> and ask.</p>\n'
    '</div></section>\n')

page("/privacy", "Privacy Policy — Ampersand, Grand Rapids MI",
     "How Ampersand's website handles the contact form: form notes go to the "
     "shop inbox; no cookies and no third-party trackers on this site.",
     privacy_body, [ld_crumb([("Home", ""), ("Privacy", "privacy")])])

# ---------------------------------------------------------------- 404 + thanks
nf_body = (
    '<section class="nf"><div class="wrap narrow">\n'
    '  <p class="kicker">Page not found</p>\n'
    '  <h1>That page isn’t here.</h1>\n'
    '  <p class="lede">But the shelves are, and so is the press.</p>\n'
    '  <p class="btnrow"><a class="btn" href="/">Back home</a> '
    '<a class="btn ghost" href="/shop-and-press">See what’s inside</a></p>\n'
    '</div></section>\n')
page("/404", "Page not found — Ampersand, Grand Rapids MI",
     "That page isn't here. Ampersand — stationery shop and 1922 letterpress, "
     "943 Fulton St. E, Grand Rapids, MI 49503.", nf_body)

th_body = (
    '<section class="nf"><div class="wrap narrow">\n'
    '  <p class="kicker">Message sent</p>\n'
    '  <h1>Got it — thank you.</h1>\n'
    '  <p class="lede">Your note is on its way to the shop inbox. We’ll get '
    'back to you at the email or number you left us.</p>\n'
    '  <p class="btnrow"><a class="btn" href="/">Back home</a> '
    '<a class="btn ghost" href="/letterpress">Watch the press work while you wait</a></p>\n'
    '</div></section>\n')
page("/thanks", "Message sent — Ampersand, Grand Rapids MI",
     "Thanks for reaching out to Ampersand — we'll reply soon.", th_body)

# ---------------------------------------------------------------- style.css
CSS = """:root{
  --ink:#1b2430; --ink-deep:#141b26; --plate:#1e6f5c; --plate-bright:#2f8d74;
  --gold:#b9892f; --paper:#f7f2e7; --card:#fcf8ef; --line:#ddd2bd; --mist:#7f796b;
  --serif:Georgia,"Iowan Old Style","Palatino Linotype","Times New Roman",serif;
  --sans:ui-sans-serif,-apple-system,"Segoe UI","Helvetica Neue",Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:var(--sans);color:#272a26;background:var(--paper);line-height:1.65;
  -webkit-font-smoothing:antialiased}
a{color:var(--plate)}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
.narrow{max-width:720px}
address{font-style:normal}
.skip{position:absolute;left:-9999px;top:0;background:var(--gold);color:#141b26;
  font-weight:800;padding:10px 18px;border-radius:0 0 10px 0;z-index:30;text-decoration:none}
.skip:focus{left:0}
/* header */
.topbar{position:sticky;top:0;z-index:20;display:flex;align-items:center;
  justify-content:space-between;gap:16px;background:var(--ink-deep);
  border-bottom:3px solid var(--plate);padding:14px 24px}
.word{font-family:var(--serif);font-size:27px;font-weight:700;letter-spacing:-.01em;
  color:var(--paper);text-decoration:none}
.word .amp{color:var(--plate-bright);font-style:italic;padding-right:2px}
.topbar nav{display:flex;gap:4px;flex-wrap:wrap}
.topbar nav a{color:#b7bfc9;text-decoration:none;font-size:12.5px;font-weight:700;
  letter-spacing:.14em;text-transform:uppercase;padding:8px 10px;border-radius:6px}
.topbar nav a:hover{color:var(--paper);background:#222c3a}
.topbar nav a.on{color:var(--ink-deep);background:var(--plate-bright)}
/* hero */
.hero{background:linear-gradient(165deg,var(--ink-deep) 0%,#26303f 100%);color:var(--paper);
  border-bottom:1px solid #313c4c;padding:88px 24px 76px;position:relative;overflow:hidden}
.watermark{position:absolute;right:-6px;top:-78px;font-family:var(--serif);font-style:italic;
  font-size:420px;line-height:1;color:#2f8d74;opacity:.16;pointer-events:none}
.kicker{font-size:12.5px;font-weight:800;letter-spacing:.24em;text-transform:uppercase;
  color:var(--plate-bright);margin-bottom:18px}
.kicker.dark{color:var(--gold)}
.hero h1{font-family:var(--serif);font-weight:700;font-size:clamp(40px,6.4vw,76px);
  line-height:1.06;letter-spacing:-.015em;margin-bottom:22px;position:relative}
.hero .lede{font-size:19px;max-width:660px;color:#e7e2d3;margin-bottom:28px}
.btn{display:inline-block;background:var(--plate-bright);color:#0f1c18;font-weight:800;
  letter-spacing:.04em;text-decoration:none;padding:14px 26px;border-radius:8px;
  border:2px solid var(--plate-bright);font-size:15px;cursor:pointer}
.btn.ghost{background:transparent;color:var(--paper);border-color:#5c6b7d}
.btn.ghost.dark{color:#272a26;border-color:#b3a88f}
.btnrow{display:flex;gap:14px;flex-wrap:wrap}
.datechip{display:inline-block;margin-top:26px;background:var(--gold);color:#141b26;
  font-weight:800;font-size:13px;letter-spacing:.18em;text-transform:uppercase;
  padding:8px 16px;border-radius:999px}
/* cards */
.board{background:var(--card);padding:56px 0;border-bottom:1px solid var(--line)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:22px}
.card{display:block;background:var(--paper);border:1px solid var(--line);
  border-top:5px solid var(--plate);border-radius:10px;padding:26px 24px;
  text-decoration:none;color:#272a26}
.card:hover{border-color:var(--plate);transform:translateY(-2px)}
.card h2{font-family:var(--serif);font-weight:700;font-size:25px;letter-spacing:-.01em;
  margin-bottom:10px}
.card p{color:#4c4f42;font-size:15px;margin-bottom:14px}
.more{font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;
  color:var(--gold)}
.chiprow{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}
.chip{border:1.5px solid var(--plate);color:var(--plate);font-size:12px;font-weight:800;
  letter-spacing:.1em;text-transform:uppercase;padding:4px 10px;border-radius:999px}
/* quote strip */
.strip{background:var(--ink-deep);color:var(--paper);padding:66px 24px;text-align:center}
.big{font-family:var(--serif);font-size:clamp(22px,3.4vw,34px);font-weight:700;
  line-height:1.35;letter-spacing:-.01em}
.attr{margin-top:14px;color:var(--plate-bright);font-size:13.5px;letter-spacing:.1em;
  text-transform:uppercase;font-weight:700}
/* hub boards */
.menusec{padding:56px 0 28px;background:var(--paper)}
.menuboard{background:var(--card);border:1px solid var(--line);
  border-top:5px solid var(--plate);border-radius:10px;padding:30px 28px;margin-bottom:26px}
.menuboard.wide{padding:36px 34px}
.menuboard h2{font-family:var(--serif);font-weight:700;font-size:clamp(22px,2.6vw,30px);
  margin-bottom:10px}
.secnote{color:#4c4f42;margin-bottom:18px}
.seccta{margin-top:4px}
.txtny{font-weight:800;text-decoration:none}
.factlist{list-style:none;background:var(--paper);border:1px solid var(--line);
  border-radius:10px;padding:8px 22px;margin:22px 0}
.factlist li{padding:14px 0;border-bottom:1px solid var(--line)}
.factlist li:last-child{border-bottom:0}
.factlist span{display:block;font-size:12px;font-weight:800;letter-spacing:.16em;
  text-transform:uppercase;color:var(--gold);margin-bottom:4px}
.factlist b{font-size:15.5px}
/* opening / map */
.opening{background:var(--card);padding:64px 0;border-bottom:1px solid var(--line)}
.opening p{color:#3c3f36;margin-bottom:16px}
.mapwrap{border:1px solid var(--line);border-radius:10px;overflow:hidden;min-height:300px;
  background:#e9e1cf}
.mapwrap iframe{width:100%;height:100%;min-height:300px;border:0;display:block}
.mapwrap.tall{margin:0 auto 56px;max-width:1080px}
.mapwrap.tall iframe{min-height:380px}
/* cta band */
.ctaband{background:var(--ink-deep);border-top:3px solid var(--gold);
  padding:52px 24px;text-align:center}
.ctat{color:var(--paper);font-family:var(--serif);font-size:23px;font-weight:700;
  margin-bottom:22px;letter-spacing:-.01em}
.ctas{display:flex;gap:14px;justify-content:center;flex-wrap:wrap}
/* page heads */
.pagehead{background:linear-gradient(165deg,var(--ink-deep),#26303f);color:var(--paper);
  padding:66px 24px 56px;border-bottom:1px solid #313c4c}
.pagehead h1{font-family:var(--serif);font-weight:700;font-size:clamp(36px,5.6vw,64px);
  line-height:1.08;letter-spacing:-.015em;margin-bottom:18px}
.pagehead .lede{color:#e7e2d3;font-size:18px;max-width:660px}
/* story */
.story{background:var(--paper);padding:56px 0}
.story p{margin-bottom:20px;font-size:16.5px;color:#33362e}
blockquote{background:var(--card);border-left:5px solid var(--plate);
  padding:22px 26px;border-radius:0 10px 10px 0;margin:26px 0;font-family:var(--serif);
  font-size:19px;font-weight:700;line-height:1.45;color:#272a26}
blockquote cite{display:block;margin-top:10px;font-family:var(--sans);font-size:13px;
  font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--gold);
  font-style:normal}
/* contact */
.contactsec{background:var(--paper);padding:56px 0 36px}
.cform{background:var(--card);border:1px solid var(--line);border-top:5px solid var(--gold);
  border-radius:10px;padding:30px 28px}
.cform label{display:block;font-size:12px;font-weight:800;letter-spacing:.14em;
  text-transform:uppercase;color:#6b6c5c;margin:14px 0 6px}
.cform label:first-of-type{margin-top:0}
.cform input,.cform textarea{width:100%;padding:12px 14px;font:inherit;font-size:15px;
  border:1.5px solid var(--line);border-radius:8px;background:var(--paper);color:#272a26}
.cform input:focus,.cform textarea:focus{outline:2px solid var(--plate);border-color:var(--plate)}
.cform .btn{margin-top:20px;background:var(--plate-bright);border-color:var(--plate-bright);
  color:#0f1c18}
.findus{padding:8px 4px}
.findus h2{font-family:var(--serif);font-weight:700;font-size:20px;margin:22px 0 8px}
.findus h2:first-child{margin-top:0}
.findus address{font-size:17px;font-weight:700;margin-bottom:8px}
.findus p{margin-bottom:10px;color:#3c3f36}
/* prose */
.prose{background:var(--paper);padding:48px 0 64px}
.prose p{margin-bottom:18px;font-size:16px;color:#33362e}
.prose h2{font-family:var(--serif);font-weight:700;font-size:22px;margin:30px 0 10px}
/* 404/thanks */
.nf{background:linear-gradient(165deg,var(--ink-deep),#26303f);color:var(--paper);
  padding:110px 24px;text-align:center}
.nf h1{font-family:var(--serif);font-weight:700;font-size:clamp(36px,6vw,64px);
  line-height:1.05;margin-bottom:18px}
.nf .lede{color:#e7e2d3;font-size:18px;margin-bottom:30px}
/* footer */
footer{background:var(--ink-deep);color:#b7bfc9;padding:56px 24px 26px;
  border-top:3px solid var(--plate)}
.fgrid{max-width:1080px;margin:0 auto 34px;display:grid;
  grid-template-columns:1.3fr 1fr 1fr 1fr;gap:32px}
.fbrand p{font-size:14px;margin-top:12px;color:#8d95a1}
footer h3{color:var(--paper);font-size:13px;letter-spacing:.16em;text-transform:uppercase;
  margin-bottom:12px}
footer p,footer address{font-size:14.5px;margin-bottom:8px}
footer a{color:var(--plate-bright);text-decoration:none}
footer a:hover{text-decoration:underline}
.footline{max-width:1080px;margin:0 auto;display:flex;justify-content:space-between;
  gap:16px;flex-wrap:wrap;border-top:1px solid #2b3644;padding-top:18px;
  font-size:13px;color:#7f8896}
@media (max-width:860px){
  .split{grid-template-columns:1fr}
  .fgrid{grid-template-columns:1fr 1fr}
  .topbar{flex-direction:column}
  .watermark{font-size:280px;top:-40px}
}
@media (max-width:540px){
  .fgrid{grid-template-columns:1fr}
  .hero{padding:64px 20px 56px}
  .factlist li{grid-template-columns:1fr}
}
"""
with open(os.path.join(PUB, "style.css"), "w", encoding="utf-8") as f:
    f.write(CSS)

# ---------------------------------------------------------------- sitemap/robots
PAGES = ["/", "/shop-and-press", "/writing-goods", "/letterpress",
         "/the-story", "/contact", "/privacy"]
urls = "\n".join(
    '  <url><loc>' + ORIGIN + p + '</loc><lastmod>' + BUILT + '</lastmod></url>'
    for p in PAGES)
with open(os.path.join(PUB, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + urls + '\n</urlset>\n')
with open(os.path.join(PUB, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\nDisallow: /open\nDisallow: /pixel.gif\n\n"
            "Sitemap: " + ORIGIN + "/sitemap.xml\n")

print("BUILD OK —",
      len(os.listdir(PUB)), "files in public/")
