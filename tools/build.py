"""Writes index.html, checklist/index.html, 404.html, sitemap.xml, llms.txt and robots.txt.
Run: python3 tools/build.py. Pages have no inline style or script (CSP), except JSON-LD."""
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jeragate.co.za/"
form = (ROOT / "tools/form.html").read_text()
MARK = (
    '<svg class="lockup-mark" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
    '<rect width="100" height="100" rx="22" fill="#0B1437"/>'
    '<g fill="none" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">'
    '<polyline points="24,28 46,50 24,72" stroke="#A78BFA"/>'
    '<polyline points="49.5,28 71.5,50 49.5,72" stroke="#ffffff"/>'
    "</g></svg>"
)

FAQ = [
    (
        "How much does a Pastel to Sage Intacct move cost?",
        "The published prices are R45,000 for One-Click Migrate, R95,000 for Light Scope, and R125,000 for Light Scope + Training. Each is confirmed in a written quote that is valid for 30 days. The price covers the move only: Sage Intacct licences and past years of transactions are extra. No VAT is added at present: JeraGate is not registered for VAT.",
    ),
    (
        "Do you bring all our history across?",
        "Not in the fixed prices. They cover your opening balances, customers, suppliers and every item still open on the cutover date. Your old system stays as it is, so you can look things up. If you need past years in Sage Intacct, we scope that with you and quote it separately.",
    ),
    (
        "Was your own move from Pastel?",
        "No. We moved from Sage Accounting. Pastel stores its data differently, and we have not yet taken a Pastel company live with this method. So a Pastel move starts with a practice run on a copy of your data. If the totals do not agree, nothing goes into your live company.",
    ),
    (
        "What was in your own move, and what was not?",
        "The full general ledger of Jera Consulting, FY2023 to FY2027 (to June 2026): 20,710 lines in 6,867 journals. Every account agreed with the source trial balance. That includes one documented balancing journal, which we will show you. Invoice-level customer and supplier history was not part of that load.",
    ),
    (
        "Will you change anything in our current system?",
        "No. We read from it or work from its exports. We do not post anything back to it.",
    ),
    (
        "What is not in the price?",
        "Sage Intacct licences, past years of transactions, stock and fixed assets, custom reports, and links to your other systems. We tell you which of these apply before you accept.",
    ),
    (
        "When do we pay?",
        "Half when you accept, half when you sign off the figures. How long you have to check them, and what counts as sign-off, is set out in the written quote before you accept.",
    ),
    (
        "Who does the work?",
        "JeraGate gives you the quote, signs the contract and stays responsible. Consultants from the Jera group do the work with us. Our own migration software reads, maps and loads the data, and a person checks the mapping and the totals.",
    ),
    (
        "Do you work with companies outside South Africa?",
        "JeraGate serves companies in South Africa.",
    ),
]


def faq_schema():
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in FAQ
        ],
    }


ORG = {
    "@context": "https://schema.org",
    "@type": ["Organization", "ProfessionalService"],
    "@id": SITE + "#org",
    "name": "JeraGate",
    "legalName": "JeraGate (Pty) Ltd",
    "url": SITE,
    "email": "ryan@jera.co.za",
    "logo": SITE + "assets/favicon.svg",
    "image": SITE + "assets/og.png",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "PostNet Suite 303, Private Bag X1",
        "addressLocality": "Melkbosstrand",
        "postalCode": "7437",
        "addressCountry": "ZA",
    },
    "areaServed": {"@type": "Country", "name": "South Africa"},
    "description": "JeraGate moves South African companies from Sage Pastel and Sage Accounting to Sage Intacct.",
    "parentOrganization": {
        "@type": "Organization",
        "name": "Jera Consulting (Pty) Ltd",
        "url": "https://jera.co.za/",
    },
}

SERVICE = {
    "@context": "https://schema.org",
    "@type": "Service",
    "@id": SITE + "#migrate",
    "name": "Pastel and Sage Accounting to Sage Intacct migration",
    "serviceType": "Accounting system migration",
    "provider": {"@id": SITE + "#org"},
    "areaServed": {"@type": "Country", "name": "South Africa"},
    "description": "Fixed-price moves from Sage Pastel or Sage Accounting to Sage Intacct, covering opening balances, customers, suppliers and open items, with a trial-balance comparison before sign-off.",
    "offers": [
        {
            "@type": "Offer",
            "name": "One-Click Migrate",
            "price": "45000",
            "priceCurrency": "ZAR",
            "description": "For one straightforward company with clean data. Opening balances, customers and suppliers, every open item, one bank account, comparison with your trial balance.",
            "url": SITE + "#prices",
        },
        {
            "@type": "Offer",
            "name": "Light Scope",
            "price": "95000",
            "priceCurrency": "ZAR",
            "description": "All of One-Click Migrate, a scoping workshop first, up to 2 companies and 5 locations, up to 3 banks and 2 currencies.",
            "url": SITE + "#prices",
        },
        {
            "@type": "Offer",
            "name": "Light Scope + Training",
            "price": "125000",
            "priceCurrency": "ZAR",
            "description": "All of Light Scope, plus 4 half-day remote sessions for up to 8 people.",
            "url": SITE + "#prices",
        },
    ],
}

WEBSITE = {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "@id": SITE + "#site",
    "url": SITE,
    "name": "JeraGate",
    "inLanguage": "en-ZA",
    "publisher": {"@id": SITE + "#org"},
}


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


def shell(title, desc, path, body, extra_ld=None, robots=None):
    up = "../" if path else ""
    home = up or "./"
    nav_items = [
        ("#proof", "Our own move"),
        ("#price", "Prices"),
        ("#how", "How it works"),
        ("#faq", "FAQ"),
        ("checklist/", "Free checklist"),
    ]
    nav = "".join(
        f'<li><a class="nav-link" href="{home if a.startswith("#") else up}{a}">{t}</a></li>'
        for a, t in nav_items
    )
    robots_tag = f'<meta name="robots" content="{robots}">' if robots else ""
    ld = [ORG, WEBSITE]
    if extra_ld:
        ld.extend(extra_ld)
    ld_html = "".join(jsonld(x) for x in ld)
    canon = SITE + path
    return f"""<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; font-src 'self'; style-src 'self'; script-src 'self' 'unsafe-inline'; connect-src https://api.web3forms.com; form-action 'self' https://api.web3forms.com; base-uri 'self'">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots_tag}
<meta name="theme-color" content="#0B1437">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="canonical" href="{canon}">
<link rel="preload" href="{up}assets/montserrat-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/tokens.css">
<link rel="stylesheet" href="{up}assets/site.css">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}assets/favicon-180.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="JeraGate">
<meta property="og:locale" content="en_ZA">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="We moved our own books first. The difference was R0.00.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}assets/og.png">
{ld_html}
</head>
<body>
<div class="bg-stage" aria-hidden="true">
  <div class="bg-gradient"></div>
  <div class="bg-grid"></div>
  <canvas id="bg"></canvas>
</div>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="container"><div class="header-inner">
<a class="lockup" href="{home}" aria-label="JeraGate, home">{MARK}<span class="lockup-text"><span class="wordmark">JeraGate</span><span class="descriptor">Moves to Sage Intacct</span></span></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav class="site-nav" id="site-nav" aria-label="Site"><ul class="nav-list">{nav}</ul></nav>
<a class="btn btn--primary btn--header header-cta" href="{home}#contact">Talk to us</a>
</div></div></header>
<main id="main" tabindex="-1">
{body}
</main>
<footer class="site-footer"><div class="container">
<p class="footer-reg">JeraGate (Pty) Ltd | Reg. no. 2026/732308/07</p>
<p>PostNet Suite 303, Private Bag X1, Melkbosstrand, 7437 | <a href="mailto:ryan@jera.co.za">ryan@jera.co.za</a></p>
<p>Part of the Jera group, with <a href="https://jera.co.za/" rel="noopener">Jera Consulting (Pty) Ltd</a>, a South African Sage business partner. <a href="{home}#popia">Privacy notice</a> · <a href="{up}llms.txt">llms.txt</a></p>
<p class="footer-tm">Sage, Sage Intacct, Sage 50cloud Pastel and Sage Accounting are trademarks of The Sage Group plc or its licensors. Sage is not responsible for this website.</p>
</div></footer>
<script src="{up}assets/site.js" defer></script>
<script src="{up}assets/campaign.js" defer></script>
</body>
</html>
"""


def pick(name, legend, opts):
    return (
        f'<fieldset class="pick"><legend>{legend}</legend><div class="opts">'
        + "".join(
            f'<label><input type="radio" name="{name}" value="{v}"{" checked" if i == 0 else ""}><span>{t}</span></label>'
            for i, (v, t) in enumerate(opts)
        )
        + "</div></fieldset>"
    )


index = f"""
<section class="hero"><div class="container hero-grid">
<div class="hero-copy">
<p class="overline">Pastel and Sage Accounting to Sage Intacct</p>
<h1>We moved our own books first. After one balancing journal, the difference was <em>R0.00.</em></h1>
<p class="lead">20,710 ledger lines, from Sage Accounting to Sage Intacct, checked account by account against the old trial balance. Now we move other South African companies, from R45,000.</p>
<div class="hero-actions"><a class="btn btn--primary" href="#price">See your price in 30 seconds</a><a href="#proof">Look at the evidence</a></div>
<div class="stat-row" aria-label="Figures from Jera Consulting's own move">
<div class="stat"><strong>20,710</strong><span>Ledger lines</span></div>
<div class="stat"><strong>6,867</strong><span>Journals</span></div>
<div class="stat"><strong>R0.00</strong><span>Difference after one balancing journal</span></div>
</div>
</div>
<div class="slip" role="img" aria-label="Summary of Jera's own move: 20,710 ledger lines, 6,867 journals, five financial years, difference R0.00">
<p class="slip-h">Trial balance check</p>
<dl><div><dt>From</dt><dd>Sage Accounting</dd></div><div><dt>To</dt><dd>Sage Intacct</dd></div><div><dt>Company</dt><dd>Jera Consulting</dd></div><div><dt>Ledger lines</dt><dd>20,710</dd></div><div><dt>Journals</dt><dd>6,867</dd></div><div><dt>Years</dt><dd>FY2023 to FY2027*</dd></div></dl>
<div class="slip-t"><span>Difference</span><strong>R0.00</strong></div>
<p class="slip-n">* To June 2026. Includes one documented balancing journal.</p></div>
</div></section>

<section class="section" id="price"><div class="container">
<div class="section-head reveal"><h2>What would your move cost?</h2><p class="section-intro">Most people have to sit through a sales call to find out. Answer six questions instead. The price covers the move only: Sage Intacct licences and past years of transactions are extra.</p></div>
<div class="quote"><form id="quote" class="quote-form">
{pick("sys", "What do you run today?", [("pastel", "Sage Pastel"), ("sa", "Sage Accounting"), ("other", "Something else")])}
{pick("co", "How many companies?", [("1", "1"), ("2", "2"), ("3", "3 or more")])}
{pick("bank", "How many bank accounts?", [("1", "1"), ("2", "2 or 3"), ("3", "4 or more")])}
{pick("cur", "How many currencies?", [("1", "Rand only"), ("2", "Rand and one other"), ("3", "More")])}
{pick("hist", "What must be in Sage Intacct on day one?", [("open", "Balances and open items"), ("full", "Past years as well")])}
{pick("train", "Do you want us to train your team?", [("no", "No"), ("yes", "Yes")])}
</form>
<div class="answer card" id="answer" aria-live="polite"><p class="overline">Your price</p><p class="big" data-price>R45,000</p><p class="opt-name" data-name>One-Click Migrate</p><p data-why>One company, one bank account and rand only. This is our standard move.</p><a class="btn btn--primary" href="#contact" data-cta>Ask for this quote</a><p class="note">We check your data first, then confirm the price in writing. Once you accept, it is fixed. We have not yet taken a Pastel company live with this method, so a Pastel price is confirmed only after a practice run on a copy of your data. No VAT is added at present: JeraGate is not registered for VAT.</p></div></div>
</div></section>

<section class="section" id="prices"><div class="container">
<div class="section-head reveal"><h2>Three prices. All of them on this page.</h2><p class="section-intro">Each is confirmed in a written quote that is valid for 30 days.</p></div>
<div class="prices">
<div class="card reveal"><h3>One-Click Migrate</h3><p class="amt">R45,000</p><p>For one straightforward company with clean data.</p><ul class="ticks"><li>Opening balances</li><li>Customers and suppliers</li><li>Every open item</li><li>One bank account</li><li>Comparison with your trial balance</li></ul></div>
<div class="card reveal"><h3>Light Scope</h3><p class="amt">R95,000</p><p>For businesses with more moving parts.</p><ul class="ticks"><li>All of One-Click Migrate</li><li>A scoping workshop first</li><li>Up to 2 companies and 5 locations</li><li>Up to 3 banks and 2 currencies</li></ul></div>
<div class="card reveal"><h3>Light Scope + Training</h3><p class="amt">R125,000</p><p>For teams new to Sage Intacct.</p><ul class="ticks"><li>All of Light Scope</li><li>4 half-day remote sessions</li><li>For up to 8 people</li></ul></div>
</div><p class="note">Bigger than this, or on another system? We scope it and quote in writing. JeraGate serves companies in South Africa.</p></div></section>

<section class="section" id="proof"><div class="container proof2">
<div class="reveal"><h2>Why we did it to ourselves first</h2>
<p class="prose">Anyone can say a migration will balance. We wanted to know what it takes, so we put our own ledger through it.</p>
<p class="prose">The first attempts were not good enough. The ready-made import files left out opening balances and part of the bank history. So we went back to the full transaction report, rebuilt every journal on its real date and compared every account again.</p>
<p class="prose">That is why we compare before you sign off, not after.</p></div>
<div class="card card--boundary reveal"><h3>What we will not hide</h3><ul><li>It is one migration, and it was our own.</li><li>It moved from Sage Accounting. We have not yet used this method to take a Pastel company live.</li><li>The match includes one balancing journal, which we can show you.</li><li>Invoice-level history was not part of it.</li></ul><p><a href="#contact">Ask to see the evidence on a call</a></p></div>
</div></section>

<section class="section" id="how"><div class="container">
<div class="section-head reveal"><h2>You decide three times. We do the rest.</h2></div>
<ol class="how3">
<li class="card reveal"><h3>You approve the map</h3><p>We show you where each old account goes in Sage Intacct. Anything unclear is a question for you, not a guess by us.</p></li>
<li class="card reveal"><h3>You check the practice run</h3><p>We load a copy of your data into a test company first. You compare the totals with your own books and tell us what looks wrong.</p></li>
<li class="card reveal"><h3>You sign off the real one</h3><p>Trial balance, customers, suppliers and bank, side by side with your old system. The second half of the fee is due when you sign off.</p></li>
</ol></div></section>

<section class="section"><div class="container check-cta card reveal"><div><h2>Not ready to talk? Start with the checklist.</h2><p class="prose">29 things to sort out before you leave Pastel. Print it and hand it to your bookkeeper. No sign-up.</p></div><a class="btn btn--primary" href="checklist/">Open the free checklist</a></div></section>

<section class="section" id="faq"><div class="container"><div class="section-head reveal"><h2>Questions buyers ask</h2><p class="section-intro">Straight answers, including what the published prices do not cover.</p></div><div class="faq">
{"".join(f'<details name="faq"><summary><h3>{q}</h3></summary><div class="faq-body"><p>{a}</p></div></details>' for q, a in FAQ)}
</div></div></section>

<section class="section" id="contact" tabindex="-1" aria-labelledby="contact-h"><div class="container"><div class="section-head"><h2 id="contact-h">Tell us what you run today</h2><p class="section-intro">You get one reply, from a person. We do not add you to a mailing list.</p></div>
<div class="contact-grid"><div>{form}</div><div class="card"><h3>What happens next</h3><ol class="steps-lite"><li>We read your message and reply by email.</li><li>If it looks like a fit, we set up a 30-minute call and show you our own reconciliation.</li><li>You get a fixed price in writing. If Sage Intacct is wrong for you, we will say so.</li></ol></div></div></div></section>
"""

CHECK = eval((ROOT / "tools/checklist.txt").read_text())
N = sum(len(i) for _, i in CHECK)
check = (
    f'<section class="hero hero--page"><div class="container"><p class="overline">Free checklist</p><h1 class="h1--page">{N} things to sort out before you leave Pastel</h1><p class="lead">Hand this to your bookkeeper. If most of it is done, your move will be far easier, whoever does it.</p><p class="hero-actions"><button class="btn btn--primary" type="button" id="print">Print or save as PDF</button><span id="done" aria-live="polite">0 of {N} done</span></p></div></section>'
    '<section class="section"><div class="container lists">'
    + "".join(
        f'<div class="card"><h2>{i}. {t}</h2>'
        + "".join(f'<label class="tick"><input type="checkbox"><span>{x}</span></label>' for x in items)
        + "</div>"
        for i, (t, items) in enumerate(CHECK, 1)
    )
    + '</div></section><section class="section noprint"><div class="container check-cta card"><div><h2>Want to know what it would cost?</h2><p class="prose">Answer six questions and see a price. We do not ask for your details.</p></div><a class="btn btn--primary" href="../#price">See your price</a></div></section>'
)

not_found = """
<section class="hero hero--page"><div class="container">
<p class="overline">JeraGate</p>
<h1 class="h1--page">That page is not on this site</h1>
<p class="lead">The address may be mistyped, or the page may have moved. The prices, the checklist and the contact form are still here.</p>
<p class="hero-actions"><a class="btn btn--primary" href="./">Go to the home page</a><a class="btn btn--ghost" href="checklist/">Open the free checklist</a></p>
</div></section>
"""

HOME_TITLE = "Pastel to Sage Intacct from R45,000 | JeraGate"
HOME_DESC = "We moved our own books to Sage Intacct first and matched every account. See the price for your move in 30 seconds."
CHECK_TITLE = f"{N}-point checklist for leaving Pastel | JeraGate"
CHECK_DESC = "What to sort out before you move from Pastel to Sage Intacct. Free, printable, no sign-up."

(ROOT / "index.html").write_text(
    shell(HOME_TITLE, HOME_DESC, "", index, extra_ld=[SERVICE, faq_schema()])
)
(ROOT / "checklist").mkdir(exist_ok=True)
(ROOT / "checklist/index.html").write_text(shell(CHECK_TITLE, CHECK_DESC, "checklist/", check))
(ROOT / "404.html").write_text(
    shell("Page not found | JeraGate", "That page is not on jeragate.co.za.", "", not_found, robots="noindex,follow")
)

today = date.today().isoformat()
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(
        f"<url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod></url>"
        for p in ("", "checklist/")
    )
    + "</urlset>\n"
)

(ROOT / "robots.txt").write_text(
    """User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: anthropic-ai
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: Applebot
Allow: /

User-agent: Applebot-Extended
Allow: /

User-agent: CCBot
Allow: /

User-agent: Bytespider
Allow: /

User-agent: meta-externalagent
Allow: /

Sitemap: https://jeragate.co.za/sitemap.xml
"""
)

(ROOT / "llms.txt").write_text(
    """# JeraGate

> JeraGate (Pty) Ltd moves South African companies from Sage Pastel and Sage Accounting to Sage Intacct. Published prices: One-Click Migrate R45,000, Light Scope R95,000, Light Scope + Training R125,000. Prices cover the move only. Sage Intacct licences and past years of transactions are extra. No VAT is added at present: JeraGate is not registered for VAT.

JeraGate is part of the Jera group, with Jera Consulting (Pty) Ltd, a South African Sage business partner.

## Proof from JeraGate's own books

Jera Consulting moved its own ledger from Sage Accounting to Sage Intacct: 20,710 ledger lines in 6,867 journals, FY2023 to FY2027 (to June 2026). After one documented balancing journal, every account agreed with the source trial balance. The difference was R0.00. Invoice-level customer and supplier history was not part of that load. The move was from Sage Accounting. JeraGate has not yet taken a Pastel company live with this method. A Pastel price is confirmed only after a practice run on a copy of the company's data.

## What the fixed prices include

- One-Click Migrate, R45,000: one straightforward company with clean data. Opening balances, customers and suppliers, every open item, one bank account, comparison with the trial balance.
- Light Scope, R95,000: all of One-Click Migrate, a scoping workshop first, up to 2 companies and 5 locations, up to 3 banks and 2 currencies.
- Light Scope + Training, R125,000: all of Light Scope, plus 4 half-day remote sessions for up to 8 people.

Each price is confirmed in a written quote that is valid for 30 days. Bigger setups are scoped and quoted in writing. Half is paid when the quote is accepted, half when the figures are signed off.

## What the prices do not include

Sage Intacct licences, past years of transactions, stock and fixed assets, custom reports, and links to other systems.

## How a move works

1. The company approves the account map.
2. JeraGate loads a copy of the data into a test company. The company compares the totals with its own books.
3. The company signs off the real load: trial balance, customers, suppliers and bank, side by side with the old system.

JeraGate reads from the current system or works from its exports. It does not post anything back.

## Pages

- Home, prices, proof, FAQ and contact: https://jeragate.co.za/
- Free 29-point checklist: https://jeragate.co.za/checklist/
- Contact: ryan@jera.co.za
- Jera Consulting: https://jera.co.za/

## Optional

- Design tokens for the Jera family of sites: https://jeragate.co.za/assets/tokens.css
"""
)

# Keep the WordPress theme aligned with the static site.
wp = ROOT / "wordpress/jeragate-theme"
wp_assets = wp / "assets"
wp_assets.mkdir(parents=True, exist_ok=True)
for name in (
    "tokens.css",
    "site.css",
    "site.js",
    "campaign.js",
    "campaign.css",
    "montserrat-latin.woff2",
    "favicon.svg",
    "favicon-32.png",
    "favicon-180.png",
    "og.png",
    "mark.svg",
):
    src = ROOT / "assets" / name
    if src.exists():
        (wp_assets / name).write_bytes(src.read_bytes())
(wp / "static-index.html").write_text((ROOT / "index.html").read_text())

print("built", N, "checklist items")
