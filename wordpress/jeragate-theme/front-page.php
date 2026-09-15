<?php
/**
 * Front page — the entire Jeragate single-page site as static markup.
 * Mirrors index.html at the repo root; keep the two in sync.
 */
$theme_uri = esc_url( get_template_directory_uri() );
?><!doctype html>
<html <?php language_attributes(); ?>>
<head>
  <meta charset="<?php bloginfo( 'charset' ); ?>">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Jeragate | Sage to Sage Intacct Migration Specialists</title>
  <meta name="description" content="Jeragate migrates businesses from Sage 50, Sage 100, Sage Accounting and Sage Evolution to Sage Intacct — cleanly, completely and without losing your history.">
  <link rel="canonical" href="https://jeragate.co.za/">
  <link rel="icon" href="<?php echo $theme_uri; ?>/assets/favicon.svg" type="image/svg+xml">

  <meta property="og:type" content="website">
  <meta property="og:url" content="https://jeragate.co.za/">
  <meta property="og:title" content="Jeragate | Sage to Sage Intacct Migration Specialists">
  <meta property="og:description" content="Move up from Sage 50, Sage 100, Sage Accounting or Sage Evolution to Sage Intacct with a specialist migration team.">
  <meta name="twitter:card" content="summary">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;600;700;800&display=swap" rel="stylesheet">
  <script>document.documentElement.classList.add("js");</script>

  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "Jeragate (Pty) Ltd",
    "url": "https://jeragate.co.za/",
    "email": "info@jeragate.co.za",
    "description": "Specialist migrations from Sage 50, Sage 100, Sage Accounting and Sage Evolution to Sage Intacct.",
    "areaServed": "ZA"
  }
  </script>
  <?php wp_head(); ?>
</head>
<body>

  <a class="skip-link" href="#main">Skip to content</a>

  <header class="site-header">
    <div class="container header-inner">
      <a class="wordmark" href="#top" aria-label="Jeragate home">
        JERA<span>GATE</span>
      </a>
      <nav class="site-nav" aria-label="Primary">
        <button type="button" class="nav-toggle" aria-expanded="false" aria-controls="nav-menu">
          <span class="nav-toggle-bar" aria-hidden="true"></span>
          Menu
        </button>
        <ul id="nav-menu" class="nav-menu">
          <li><a href="#migrations">Migrations</a></li>
          <li><a href="#why-intacct">Why Intacct</a></li>
          <li><a href="#process">Process</a></li>
          <li><a class="nav-cta" href="#contact">Contact</a></li>
        </ul>
      </nav>
    </div>
  </header>

  <main id="main" tabindex="-1">

    <!-- Hero -->
    <section class="hero" id="top">
      <div class="glow glow-pink" aria-hidden="true"></div>
      <div class="glow glow-blue" aria-hidden="true"></div>
      <div class="glow glow-teal" aria-hidden="true"></div>
      <div class="orbit" aria-hidden="true"></div>
      <div class="container hero-inner reveal">
        <p class="kicker">Sage Intacct migration specialists</p>
        <h1>Outgrown your Sage product?<br><strong>Move up to Sage&nbsp;Intacct.</strong></h1>
        <p class="lede">
          Jeragate moves businesses from Sage&nbsp;50, Sage&nbsp;100, Sage&nbsp;Accounting and
          Sage&nbsp;Evolution to Sage&nbsp;Intacct — cleanly, completely and without losing your history.
        </p>
        <div class="cta-row">
          <a class="btn btn-primary" href="#contact">Start your migration</a>
          <a class="btn btn-ghost" href="#process">See how it works</a>
        </div>
      </div>
    </section>

    <!-- Migration paths -->
    <section class="section" id="migrations">
      <div class="container">
        <p class="kicker reveal">Where you are today</p>
        <h2 class="reveal">One destination. <strong>Four proven paths.</strong></h2>
        <p class="section-lede reveal">
          Every product stores its data differently. We migrate each one with a
          purpose-built playbook, not a generic import.
        </p>
        <div class="card-grid">
          <article class="card reveal">
            <h3>Sage 50 <span class="visually-hidden">to</span><span class="arrow" aria-hidden="true">→</span> Intacct</h3>
            <p>Escape the limits of a desktop ledger. We restructure your accounts into
               Intacct dimensions and bring opening balances and open items across intact.</p>
          </article>
          <article class="card reveal">
            <h3>Sage 100 <span class="visually-hidden">to</span><span class="arrow" aria-hidden="true">→</span> Intacct</h3>
            <p>Move a mature mid-market system to the cloud — master data, open
               transactions and multi-year comparatives mapped and reconciled.</p>
          </article>
          <article class="card reveal">
            <h3>Sage Accounting <span class="visually-hidden">to</span><span class="arrow" aria-hidden="true">→</span> Intacct</h3>
            <p>When entry-level cloud accounting runs out of road, step up to real
               multi-entity finance without re-keying a single customer or supplier.</p>
          </article>
          <article class="card reveal">
            <h3>Sage Evolution <span class="visually-hidden">to</span><span class="arrow" aria-hidden="true">→</span> Intacct</h3>
            <p>Retire the on-premise database. We translate Evolution's structures —
               projects, segments, inventory — into their native Intacct equivalents.</p>
          </article>
        </div>
      </div>
    </section>

    <!-- Why Intacct -->
    <section class="section section-alt" id="why-intacct">
      <div class="container">
        <p class="kicker reveal">Why Sage Intacct</p>
        <h2 class="reveal">Finance that <strong>scales with you.</strong></h2>
        <div class="benefit-grid">
          <div class="benefit reveal">
            <h3>Multi-entity, one login</h3>
            <p>Consolidate companies, currencies and inter-company eliminations in minutes, not month-end marathons.</p>
          </div>
          <div class="benefit reveal">
            <h3>Dimensions, not segments</h3>
            <p>Tag transactions by department, project, location or anything else — and stop maintaining a bloated chart of accounts.</p>
          </div>
          <div class="benefit reveal">
            <h3>Real-time dashboards</h3>
            <p>Board-ready reporting that is always current, with drill-down from any number to the source document.</p>
          </div>
          <div class="benefit reveal">
            <h3>Automation built in</h3>
            <p>AP workflows, bank feeds, revenue recognition and approvals that remove the manual grind.</p>
          </div>
          <div class="benefit reveal">
            <h3>Open API</h3>
            <p>Connect payroll, CRM, inventory and industry systems through a modern, well-documented API.</p>
          </div>
          <div class="benefit reveal">
            <h3>True cloud</h3>
            <p>No servers, no version upgrades, no VPN. Your finance team works securely from anywhere.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Process -->
    <section class="section" id="process">
      <div class="container">
        <p class="kicker reveal">How we migrate</p>
        <h2 class="reveal">A migration you can <strong>reconcile to the cent.</strong></h2>
        <ol class="steps">
          <li class="step reveal">
            <span class="step-num" aria-hidden="true">01</span>
            <h3>Assess</h3>
            <p>We audit your current system — chart of accounts, modules, integrations,
               data quality — and agree exactly what moves and what gets left behind.</p>
          </li>
          <li class="step reveal">
            <span class="step-num" aria-hidden="true">02</span>
            <h3>Map</h3>
            <p>Your accounts are redesigned into Intacct dimensions, and every master
               record and open item is mapped to its new home.</p>
          </li>
          <li class="step reveal">
            <span class="step-num" aria-hidden="true">03</span>
            <h3>Migrate</h3>
            <p>Automated, repeatable migration runs — tested in a sandbox first, then
               executed against a locked cut-over date.</p>
          </li>
          <li class="step reveal">
            <span class="step-num" aria-hidden="true">04</span>
            <h3>Validate &amp; go live</h3>
            <p>Trial balances reconciled to the cent, users trained, and hypercare
               support until your first month-end closes clean.</p>
          </li>
        </ol>
      </div>
    </section>

    <!-- Contact -->
    <section class="section section-contact" id="contact">
      <div class="glow glow-pink glow-small" aria-hidden="true"></div>
      <div class="container contact-inner reveal">
        <h2>Ready to <strong>move up?</strong></h2>
        <p class="section-lede">
          Tell us which Sage product you run today and we'll map out your route to Sage Intacct.
        </p>
        <a class="btn btn-primary btn-lg" href="mailto:info@jeragate.co.za">info@jeragate.co.za</a>
      </div>
    </section>

  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <p>© <span id="year">2026</span> Jeragate (Pty) Ltd. All rights reserved.</p>
      <p class="fineprint">Sage, Sage Intacct, Sage 50, Sage 100, Sage Accounting and Sage Evolution are trademarks of The Sage Group plc or its licensors.</p>
    </div>
  </footer>

  <?php wp_footer(); ?>
</body>
</html>
