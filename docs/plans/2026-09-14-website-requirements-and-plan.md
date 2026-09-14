# Jeragate.co.za — Requirements & Build Plan

Date: 2026-09-14 · Workflow: ECC (plan → implement → review → verify)

## What Jeragate is

Jeragate (Pty) Ltd is the migration specialist for moving Sage customers from
smaller Sage products — **Sage 50, Sage 100, Sage Accounting and Sage Evolution** —
up to **Sage Intacct**.

## Requirements (confirmed with Ryan)

- Single-page site: hero, value proposition, migration paths, process, contact.
- Branding matched to JERA Consulting (jera.co.za), extracted from the live site:
  - Background near-black `#060606` / section panels `#0a0a0a`
  - Headings white, light/semibold Manrope; body text `#a7aabb`
  - Accent: hot pink `#ff1493` family (buttons/CTAs), colourful soft glow orbs,
    thin orbit-ring line art
  - Font: Manrope (Google Fonts)
- Contact: email only — `info@jeragate.co.za` (mailto link; no form/backend).
- Plain HTML/CSS/JS, no build step. Deploys to GitHub Pages on push to `main`.

## Non-goals

- No multi-page navigation, no CMS, no contact form backend, no analytics.
- No claims of formal affiliation with JERA Consulting or Sage beyond
  describing the migration service itself.

## Page structure

1. Header — wordmark + anchor nav (Why Intacct · Migrations · Process · Contact)
2. Hero — "Outgrown your Sage product? Move up to Sage Intacct." + CTA
3. Migration paths — four cards: Sage 50, Sage 100, Sage Accounting, Sage Evolution → Intacct
4. Why Sage Intacct — benefit grid
5. Process — 4 steps: Assess → Map → Migrate → Validate & go live
6. Contact — email CTA
7. Footer — © Jeragate (Pty) Ltd

## Technical checklist (ECC seo / frontend-a11y skills)

- One H1; logical H2/H3 hierarchy; semantic landmarks (header/main/footer/nav)
- Title ≈50–60 chars; meta description ≈120–160 chars; canonical; OG/Twitter tags
- JSON-LD Organization schema; `sitemap.xml`; robots.txt references sitemap
- WCAG AA contrast on all text; keyboard-visible focus; `prefers-reduced-motion`
- Responsive at 375 / 768 / 1440; no horizontal scroll
- Files: `index.html`, `assets/css/styles.css`, `assets/js/main.js`,
  `assets/favicon.svg`, `sitemap.xml`

## Verification (ECC browser-qa / verification-loop)

- Serve locally, check console for errors, screenshot at mobile + desktop
- Click every anchor link; verify mailto link
- Review pass before commit; no push to `main` without Ryan's confirmation
