# Handoff: Take jeragate.co.za live on WordPress

Date: 2026-09-15 · Owner: Ryan de Kock → Dante · Status: theme built, awaiting wp-admin steps

## Context (2 minutes)

Jeragate (Pty) Ltd migrates Sage customers (Sage 50, Sage 100, Sage Accounting,
Sage Evolution) to Sage Intacct. A single-page marketing site was built, reviewed
and verified. It exists in two forms, both generated from one repo:

- **Repo**: https://github.com/Ryzo9518/jeragate-site (branch `main`)
- **Staging (live now)**: https://ryzo9518.github.io/jeragate-site/ — static
  build (`index.html` + `assets/`), auto-deploys on every push to `main`.
  Use this to see exactly what the finished site must look like.
- **Production (your job)**: https://jeragate.co.za — a fresh WordPress install
  at the hosting provider. The site ships as a WordPress theme in
  `wordpress/jeragate-theme/`; a ready-made `jeragate-theme.zip` is with Ryan.

The theme is a minimal wrapper: `front-page.php` holds the same markup as
`index.html`, `style.css` the same CSS, `functions.php` enqueues the JS and
strips unused WP head output. **If you edit page content later, change BOTH
`index.html` and `wordpress/jeragate-theme/front-page.php`** — they are kept in
sync by hand.

## Credentials

Get the wp-admin login from Ryan via a password manager — do not use the
credentials from the hosting welcome email as-is: that password travelled in
plaintext and must be treated as compromised.

## Tasks

### 1. Secure the admin account (first, before anything else)

- Log in at https://jeragate.co.za/wp-login.php
- Users → Profile → Set New Password (generate, store in the password manager)
- If the hosting panel offers it, enable 2FA on the account.

### 2. Install the theme

- Get `jeragate-theme.zip` from Ryan (or zip the `wordpress/jeragate-theme/`
  folder from the repo — the folder itself must be the zip root).
- Appearance → Themes → Add New Theme → Upload Theme → select the zip →
  Install Now → Activate.
- Load https://jeragate.co.za — it should immediately render the dark
  single-page site (compare against the staging URL above).

### 3. Housekeeping

- Delete unused default themes (keep one Twenty-* theme as fallback).
- Delete pre-installed plugins you won't use (Akismet, Hello Dolly).
- Settings → General: confirm Site Title "Jeragate" and correct timezone
  (Africa/Johannesburg).
- Keep WordPress core auto-updates enabled.

### 4. Verify (checklist)

- [ ] Homepage renders identically to staging at desktop and ~375px mobile width
- [ ] No JS errors in the browser console
- [ ] All four nav anchors scroll to their sections; mobile Menu opens/closes
- [ ] The contact button opens a mail draft to info@jeragate.co.za
- [ ] View-source: `<title>` reads "Jeragate | Sage to Sage Intacct Migration
      Specialists", canonical is `https://jeragate.co.za/`
- [ ] https://jeragate.co.za/wp-sitemap.xml responds (WordPress core sitemap)

### 5. Report back

Tell Ryan when the theme is active — Claude will run an outside-in verification
pass (rendering, assets, console, mobile) against the live domain.

## Known follow-ups (not blocking)

- **og:image**: no social-preview image yet. Needs a 1200×630 PNG added to both
  the theme and `index.html` once a logo/brand asset exists.
- **info@jeragate.co.za** must actually exist as a mailbox/alias at the mail host.
- The GitHub Pages copy stays as free staging; its canonical tag points at
  jeragate.co.za, so there is no SEO conflict.
