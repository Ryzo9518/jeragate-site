"""Writes index.html, checklist/index.html and sitemap.xml. Run: python3 tools/build.py. The pages have no inline style or script (CSP)."""
import re
from datetime import date
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jeragate.co.za/"
form = (ROOT / "tools/form.html").read_text()
MARK = '<svg class="lockup-mark" viewBox="0 0 100 100" aria-hidden="true" focusable="false"><rect width="100" height="100" rx="22" fill="#241230"/><g fill="none" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><polyline points="24,28 46,50 24,72" stroke="#ee255e"/><polyline points="49.5,28 71.5,50 49.5,72" stroke="#ffffff"/></g></svg>'

def shell(title, desc, path, body):
    up = "../" if path else ""
    home = up or "./"
    nav = "".join(f'<li><a class="nav-link" href="{home if a.startswith("#") else up}{a}">{t}</a></li>' for a, t in [("#proof", "Our own move"), ("#price", "Prices"), ("#how", "How it works"), ("checklist/", "Free checklist")])
    return f'''<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; font-src 'self'; style-src 'self'; script-src 'self'; connect-src https://api.web3forms.com; form-action 'self' https://api.web3forms.com; base-uri 'self'">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#241230">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="canonical" href="{SITE}{path}">
<link rel="preload" href="{up}assets/montserrat-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/site.css">
<link rel="stylesheet" href="{up}assets/campaign.css">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}assets/favicon-180.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="JeraGate"><meta property="og:locale" content="en_ZA">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}assets/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="We moved our own books first.">
<meta name="twitter:card" content="summary_large_image">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="container"><div class="header-inner">
<a class="lockup" href="{home}" aria-label="JeraGate, home">{MARK}<span class="lockup-text"><span class="wordmark">JeraGate</span><span class="descriptor">Moves to Sage Intacct</span></span></a>
<nav class="site-nav" aria-label="Site"><ul class="nav-list">{nav}</ul></nav>
<a class="btn btn--primary btn--header" href="{home}#contact">Talk to us</a>
</div></div></header>
<main id="main" tabindex="-1">
{body}
</main>
<footer class="site-footer"><div class="container">
<p class="footer-reg">JeraGate (Pty) Ltd | Reg. no. 2026/732308/07</p>
<p>PostNet Suite 303, Private Bag X1, Melkbosstrand, 7437 | <a href="mailto:ryan@jera.co.za">ryan@jera.co.za</a></p>
<p>Part of the Jera group, with <a href="https://jera.co.za/" rel="noopener">Jera Consulting (Pty) Ltd</a>, a South African Sage business partner. <a href="{home}#popia">Privacy notice</a></p>
<p class="footer-tm">Sage, Sage Intacct, Sage 50cloud Pastel and Sage Accounting are trademarks of The Sage Group plc or its licensors. Sage is not responsible for this website.</p>
</div></footer>
<script src="{up}assets/site.js" defer></script><script src="{up}assets/campaign.js" defer></script>
</body>
</html>
'''

def pick(name, legend, opts):
    return f'<fieldset class="pick"><legend>{legend}</legend><div class="opts">' + "".join(
        f'<label><input type="radio" name="{name}" value="{v}"{" checked" if i == 0 else ""}><span>{t}</span></label>' for i, (v, t) in enumerate(opts)) + "</div></fieldset>"

FAQ = [
 ("Do you bring all our history across?", "Not in the fixed prices. They cover your opening balances, customers, suppliers and every item still open on the cutover date. Your old system stays as it is, so you can look things up. If you need past years in Sage Intacct, we scope that with you and quote it separately."),
 ("Was your own move from Pastel?", "No. We moved from Sage Accounting. Pastel stores its data differently, and we have not yet taken a Pastel company live with this method. So a Pastel move starts with a practice run on a copy of your data. If the totals do not agree, nothing goes into your live company."),
 ("What was in your own move, and what was not?", "The full general ledger of Jera Consulting, FY2023 to FY2027 (to June 2026): 20,710 lines in 6,867 journals. Every account agreed with the source trial balance. That includes one documented balancing journal, which we will show you. Invoice-level customer and supplier history was not part of that load."),
 ("Will you change anything in our current system?", "No. We read from it or work from its exports. We do not post anything back to it."),
 ("What is not in the price?", "Sage Intacct licences, past years of transactions, stock and fixed assets, custom reports, and links to your other systems. We tell you which of these apply before you accept."),
 ("When do we pay?", "Half when you accept, half when you sign off the figures. How long you have to check them, and what counts as sign-off, is set out in the written quote before you accept."),
 ("Who does the work?", "JeraGate gives you the quote, signs the contract and stays responsible. Consultants from the Jera group do the work with us. Our own migration software reads, maps and loads the data, and a person checks the mapping and the totals."),
]
index = f'''
<section class="hero-dark on-dark"><div class="container hero2">
<div>
<p class="overline">Pastel and Sage Accounting to Sage Intacct</p>
<h1>We moved our own books first. After one balancing journal, the difference was <span class="zero">R0.00.</span></h1>
<p class="lead">20,710 ledger lines, from Sage Accounting to Sage Intacct, checked account by account against the old trial balance. Now we move other South African companies, from R45,000.</p>
<div class="hero-actions"><a class="btn btn--on-dark" href="#price">See your price in 30 seconds</a><a href="#proof">Look at the evidence</a></div>
</div>
<div class="slip" role="img" aria-label="Summary of Jera's own move: 20,710 ledger lines, 6,867 journals, five financial years, difference R0.00">
<p class="slip-h">Trial balance check</p>
<dl><div><dt>From</dt><dd>Sage Accounting</dd></div><div><dt>To</dt><dd>Sage Intacct</dd></div><div><dt>Company</dt><dd>Jera Consulting</dd></div><div><dt>Ledger lines</dt><dd>20,710</dd></div><div><dt>Journals</dt><dd>6,867</dd></div><div><dt>Years</dt><dd>FY2023 to FY2027*</dd></div></dl>
<div class="slip-t"><span>Difference</span><strong>R0.00</strong></div>
<p class="slip-n">* To June 2026. Includes one documented balancing journal.</p></div>
</div></section>

<section class="section" id="price"><div class="container">
<div class="section-head"><h2>What would your move cost?</h2><p class="section-intro">Most people have to sit through a sales call to find out. Answer six questions instead. The price covers the move only: Sage Intacct licences and past years of transactions are extra.</p></div>
<div class="quote"><form id="quote" class="quote-form">
{pick("sys", "What do you run today?", [("pastel", "Sage Pastel"), ("sa", "Sage Accounting"), ("other", "Something else")])}
{pick("co", "How many companies?", [("1", "1"), ("2", "2"), ("3", "3 or more")])}
{pick("bank", "How many bank accounts?", [("1", "1"), ("2", "2 or 3"), ("3", "4 or more")])}
{pick("cur", "How many currencies?", [("1", "Rand only"), ("2", "Rand and one other"), ("3", "More")])}
{pick("hist", "What must be in Sage Intacct on day one?", [("open", "Balances and open items"), ("full", "Past years as well")])}
{pick("train", "Do you want us to train your team?", [("no", "No"), ("yes", "Yes")])}
</form>
<div class="answer" id="answer" aria-live="polite"><p class="overline">Your price</p><p class="big" data-price>R45,000</p><p class="opt-name" data-name>One-Click Migrate</p><p data-why>One company, one bank account and rand only. This is our standard move.</p><a class="btn btn--primary" href="#contact" data-cta>Ask for this quote</a><p class="note">We check your data first, then confirm the price in writing. Once you accept, it is fixed. We have not yet taken a Pastel company live with this method, so a Pastel price is confirmed only after a practice run on a copy of your data. No VAT is added at present: JeraGate is not registered for VAT.</p></div></div>
</div></section>

<section class="section tint"><div class="container">
<div class="section-head"><h2>Three prices. All of them on this page.</h2><p class="section-intro">Each is confirmed in a written quote that is valid for 30 days.</p></div>
<div class="prices">
<div class="card card--raised"><h3>One-Click Migrate</h3><p class="amt">R45,000</p><p>For one straightforward company with clean data.</p><ul class="ticks"><li>Opening balances</li><li>Customers and suppliers</li><li>Every open item</li><li>One bank account</li><li>Comparison with your trial balance</li></ul></div>
<div class="card card--raised"><h3>Light Scope</h3><p class="amt">R95,000</p><p>For businesses with more moving parts.</p><ul class="ticks"><li>All of One-Click Migrate</li><li>A scoping workshop first</li><li>Up to 2 companies and 5 locations</li><li>Up to 3 banks and 2 currencies</li></ul></div>
<div class="card card--raised"><h3>Light Scope + Training</h3><p class="amt">R125,000</p><p>For teams new to Sage Intacct.</p><ul class="ticks"><li>All of Light Scope</li><li>4 half-day remote sessions</li><li>For up to 8 people</li></ul></div>
</div><p class="note">Bigger than this, or on another system? We scope it and quote in writing. JeraGate serves companies in South Africa.</p></div></section>

<section class="section" id="proof"><div class="container proof2">
<div><h2>Why we did it to ourselves first</h2>
<p class="prose">Anyone can say a migration will balance. We wanted to know what it takes, so we put our own ledger through it.</p>
<p class="prose">The first attempts were not good enough. The ready-made import files left out opening balances and part of the bank history. So we went back to the full transaction report, rebuilt every journal on its real date and compared every account again.</p>
<p class="prose">That is why we compare before you sign off, not after.</p></div>
<div class="card card--boundary"><h3>What we will not hide</h3><ul><li>It is one migration, and it was our own.</li><li>It moved from Sage Accounting. We have not yet used this method to take a Pastel company live.</li><li>The match includes one balancing journal, which we can show you.</li><li>Invoice-level history was not part of it.</li></ul><p><a href="#contact">Ask to see the evidence on a call</a></p></div>
</div></section>

<section class="section tint" id="how"><div class="container">
<div class="section-head"><h2>You decide three times. We do the rest.</h2></div>
<ol class="how3">
<li><h3>You approve the map</h3><p>We show you where each old account goes in Sage Intacct. Anything unclear is a question for you, not a guess by us.</p></li>
<li><h3>You check the practice run</h3><p>We load a copy of your data into a test company first. You compare the totals with your own books and tell us what looks wrong.</p></li>
<li><h3>You sign off the real one</h3><p>Trial balance, customers, suppliers and bank, side by side with your old system. The second half of the fee is due when you sign off.</p></li>
</ol></div></section>

<section class="section"><div class="container check-cta"><div><h2>Not ready to talk? Start with the checklist.</h2><p class="prose">29 things to sort out before you leave Pastel. Print it and hand it to your bookkeeper. No sign-up.</p></div><a class="btn btn--primary" href="checklist/">Open the free checklist</a></div></section>

<section class="section tint" id="faq"><div class="container"><div class="section-head"><h2>Fair questions</h2></div><div class="faq">
{"".join(f'<details name="faq"><summary><h3>{q}</h3></summary><div class="faq-body"><p>{a}</p></div></details>' for q, a in FAQ)}
</div></div></section>

<section class="section" id="contact" tabindex="-1" aria-labelledby="contact-h"><div class="container"><div class="section-head"><h2 id="contact-h">Tell us what you run today</h2><p class="section-intro">You get one reply, from a person. We do not add you to a mailing list.</p></div>
<div class="contact-grid"><div>{form}</div><div class="card card--raised"><h3>What happens next</h3><ol class="steps-lite"><li>We read your message and reply by email.</li><li>If it looks like a fit, we set up a 30-minute call and show you our own reconciliation.</li><li>You get a fixed price in writing. If Sage Intacct is wrong for you, we will say so.</li></ol></div></div></div></section>
'''
ns = {"page": lambda *a, **k: None, "faq_html": lambda x: "", "faq_schema": lambda x: {}, "href": lambda a, b: "", "DOMAIN": ""}
CHECK = eval((ROOT / "tools/checklist.txt").read_text())
N = sum(len(i) for _, i in CHECK)
check = f'''<section class="hero-dark on-dark"><div class="container"><h1 class="h1--page">{N} things to sort out before you leave Pastel</h1><p class="lead">Hand this to your bookkeeper. If most of it is done, your move will be far easier, whoever does it.</p><p class="hero-actions"><button class="btn btn--on-dark" type="button" id="print">Print or save as PDF</button><span id="done" aria-live="polite">0 of {N} done</span></p></div></section>
<section class="section"><div class="container lists">''' + "".join(f'<div class="card"><h2>{i}. {t}</h2>' + "".join(f'<label class="tick"><input type="checkbox"><span>{x}</span></label>' for x in items) + "</div>" for i, (t, items) in enumerate(CHECK, 1)) + '''</div></section>
<section class="section tint noprint"><div class="container check-cta"><div><h2>Want to know what it would cost?</h2><p class="prose">Answer six questions and see a price. We do not ask for your details.</p></div><a class="btn btn--primary" href="../#price">See your price</a></div></section>'''
(ROOT / "index.html").write_text(shell("Pastel to Sage Intacct from R45,000 | JeraGate", "We moved our own books to Sage Intacct first and matched every account. See the price for your move in 30 seconds.", "", index))
(ROOT / "checklist/index.html").write_text(shell(f"{N}-point checklist for leaving Pastel | JeraGate", "What to sort out before you move from Pastel to Sage Intacct. Free, printable, no sign-up.", "checklist/", check))
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{date.today()}</lastmod></url>" for p in ("", "checklist/")) + "</urlset>\n")
print("built", N, "checklist items")
