# Jera family design tokens

`assets/tokens.css` is the shared token contract for JeraGate, Jera Consulting and later JeraXis.

**Keep the token names stable.** Each site may set its own values. JeraGate uses the purple, futuristic values in this repository. Jera Consulting is moving to its letterhead look (white, navy and cobalt, Jera Red `#911431`, Arial, diagonal bands) and will reuse these same names with those values.

## How to use

1. Copy the token **names** from `assets/tokens.css`.
2. Set values for that site.
3. Load the token file before component CSS.
4. Refer to tokens only. Do not hard-code hex values in page CSS.

Do not rename, drop or alias tokens. A component written against `--lav` or `--ink` must keep working when another site assigns different values.

## Colour names

| Token | JeraGate value | Role |
| --- | --- | --- |
| `--ink` | `#0B1437` | Strongest ink, button text on the accent |
| `--body` | `#39415F` | Body text on a light ground |
| `--purple` | `#6D28D9` | Strong brand colour, hover and emphasis |
| `--paper` | `#F6F5F1` | Light page ground |
| `--line` | `#DAD8E6` | Borders on a light ground |
| `--lav` | `#A78BFA` | Accent, links, primary buttons |
| `--void` | `#070C24` | Page ground |
| `--navy` | `#0B1437` | Same family as `--ink` |
| `--navy-mid` | `#141C4A` | Raised surface |
| `--card` | `rgba(20, 28, 74, 0.78)` | Card fill |
| `--card-solid` | `#141C4A` | Solid card fill |
| `--overlay` | `rgba(7, 12, 36, 0.72)` | Scrim |
| `--text` | `#D8D6EA` | Body text on the page ground |
| `--text-bright` | `#FFFFFF` | Headings |
| `--text-muted` | `#B4B1D2` | Secondary text |
| `--text-soft` | `#C9C6E6` | Nav and captions |
| `--on-lav` | `#0B1437` | Text on `--lav` |
| `--hairline` | `rgba(255, 255, 255, 0.16)` | Card and header borders |
| `--hairline-strong` | `rgba(167, 139, 250, 0.45)` | Stronger border |
| `--focus` | `#A78BFA` | Focus ring |
| `--danger` | `#FDA4AF` | Form errors |
| `--danger-bg` | `rgba(190, 18, 60, 0.18)` | Error panel |
| `--ok` | `#A78BFA` | Positive state |

On JeraGate, contrast against `--void` is: `--lav` 7.10:1, `--text` 13.55:1, `--text-muted` 9.35:1, `--text-bright` 19.32:1. `--on-lav` on `--lav` is 6.60:1.

Jera Consulting can map the same names onto letterhead colours, for example `--paper` as white, `--ink` as navy, `--lav` or `--purple` as Jera Red `#911431`, and `--font-sans` as Arial.

## Type names

| Token | JeraGate value |
| --- | --- |
| `--font-sans` | Montserrat, then system UI |
| `--font-mono` | ui-monospace stack |
| `--fs-display` | `clamp(2.25rem, 1.4rem + 3.4vw, 4.25rem)` |
| `--fs-h1` | `clamp(1.875rem, 1.4rem + 1.8vw, 3rem)` |
| `--fs-h2` | `clamp(1.5rem, 1.25rem + 1vw, 2.15rem)` |
| `--fs-h3` | `1.25rem` |
| `--fs-lead` | `1.1875rem` |
| `--fs-body` | `1.0625rem` |
| `--fs-small` | `0.9375rem` |
| `--fs-caption` | `0.8125rem` |
| `--fs-overline` | `0.75rem` |
| `--fs-button` | `1rem` |
| `--lh-tight` | `1.08` |
| `--lh-body` | `1.6` |
| `--tracking-display` | `-0.03em` |
| `--tracking-overline` | `0.14em` |

## Space names

`--s-1` 4px through `--s-10` 128px: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128.

## Radii names

| Token | JeraGate value |
| --- | --- |
| `--radius-chip` | 8px |
| `--radius-control` | 12px |
| `--radius-card` | 18px |
| `--radius-pill` | 999px |

## Depth names

| Token | JeraGate value |
| --- | --- |
| `--shadow-card` | `0 10px 30px rgba(0, 0, 0, 0.25)` |
| `--shadow-card-hover` | `0 18px 44px rgba(109, 40, 217, 0.35)` |

## Motion names

| Token | JeraGate value |
| --- | --- |
| `--dur-fast` | 150ms |
| `--dur` | 220ms |
| `--dur-slow` | 600ms |
| `--dur-bg` | 28s |
| `--ease` | `cubic-bezier(0.22, 1, 0.36, 1)` |

Honour `prefers-reduced-motion: reduce`: stop background motion, skip reveal transforms, and keep state changes instant.

## Layout names

| Token | JeraGate value |
| --- | --- |
| `--container` | 1120px |
| `--measure` | 64ch |
| `--header-h` | 72px |
| `--tap` | 44px |

Tap targets on every site in the family must be at least `--tap`.
