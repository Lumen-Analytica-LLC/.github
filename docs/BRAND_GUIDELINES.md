# Brand Guidelines: GitHub Organization

How the Lumen Analytica brand is applied on GitHub. The official website, [lumenanalytica.io](https://lumenanalytica.io), is the authority. When this document and the website disagree, the website wins and this document should be updated.

## Provenance

Every value below was taken from the website source repository, [`Lumen-Analytica-LLC/lumenanalytica.github.io`](https://github.com/Lumen-Analytica-LLC/lumenanalytica.github.io), and checked against the live site.

| What | Source file in the website repository |
|:--|:--|
| Colors, type scale, font stacks | `src/styles/global.css` |
| Web font loading (families, weights) | `src/components/MainHead.astro` |
| Header wordmark, navigation, social links | `src/components/Nav.astro` |
| Positioning, taglines, home page copy | `src/i18n/home.ts` |
| Five-stage method, service descriptions | `src/i18n/approach.ts`, `src/content/services/*.md` |
| Contact email, booking link | `src/config/contact.ts` |
| Company background, values, location | `src/pages/about.astro` |

Last verified: 2026-11-28, against website commit `6647e96`.

## Identity

| Item | Value |
|:--|:--|
| Legal name | Lumen Analytica, LLC |
| Name in running text | Lumen Analytica (not "Lumen", not "LA") |
| Positioning | Operational digital twins · Rio Grande Valley & South Texas |
| Primary tagline | *See your operation’s day before it happens.* |
| Supporting lines | *Where waiting costs money.* · *A dashboard tells you what happened. A twin shows you what would happen.* |
| Location | McAllen, Texas |
| Contact | insights@lumenanalytica.io · [Book a call](https://cal.com/lumenanalytica/consultation) |

Retired lines: *Clarity through data. Decisions with rigor.* and the "data consulting firm" positioning from the earlier GitHub profile. Neither appears on the website, so neither should appear on GitHub.

## Logo

The website does not currently publish a logo mark. Its header uses a text wordmark, "Lumen Analytica" set in Rubik. Its `favicon.svg` is the default Astro starter icon, not a Lumen Analytica mark.

GitHub assets therefore use the **wordmark only**:

- `profile/assets/logo.svg`: "Lumen Analytica" in Rubik SemiBold (600), with the text converted to outlines. It switches between `#090b11` and `#ffffff` using `prefers-color-scheme`.
- Do not recolor the wordmark with the accent or with gradients.
- Leave clear space around it of at least the cap height of the "L".
- Do not create or approximate a pictorial mark (for example the "Eye of Lumen") until an approved master file exists. When it does, add it to the website first, then here, and update this section.

## Color

### Neutrals

The website defines one gray ramp and inverts it for dark mode. Token names are the CSS custom properties in `global.css`.

| Token | Light | Dark | Role |
|:--|:--|:--|:--|
| `--gray-0` | `#090b11` | `#ffffff` | Wordmark, strongest text |
| `--gray-50` | `#141925` | `#f3f4f7` | |
| `--gray-100` | `#283044` | `#e3e6ee` | Headings |
| `--gray-200` | `#3d4663` | `#c3cadb` | Body text |
| `--gray-300` | `#505d84` | `#a3acc8` | Navigation links |
| `--gray-400` | `#6474a2` | `#8490b5` | |
| `--gray-500` | `#8490b5` | `#6474a2` | Muted labels |
| `--gray-600` | `#a3acc8` | `#505d84` | |
| `--gray-700` | `#c3cadb` | `#3d4663` | Rules, tracks |
| `--gray-800` | `#e3e6ee` | `#283044` | Borders |
| `--gray-900` | `#f3f4f7` | `#141925` | Subtle surfaces |
| `--gray-999` | `#ffffff` | `#090b11` | Page background |

### Accent

| Token | Light | Dark |
|:--|:--|:--|
| `--accent-light` | `#c561f6` | `#1c0056` |
| `--accent-regular` | `#7611a6` | `#7611a6` |
| `--accent-dark` | `#1c0056` | `#c561f6` |
| Link color | `#7611a6` | `#c561f6` |

The website builds its gradients from these stops (`#c561f6` → `#7611a6` → `#1c0056`; the dark-mode first stop is `#4c11c6`). The GitHub assets **do not use gradients**. They use the link color as a flat accent: `#7611a6` in light mode and `#c561f6` in dark mode.

Use the accent for one element per composition: an eyebrow, a rule or a highlighted series. It is not for body text.

### Status colors

The demo twins (`src/twin/twin-theme.css`) use semantic colors, for example ok `#1f9d63`, warn `#d98a00` and bad `#d43c3c`. They are reserved for data. Keep them out of branding.

## Typography

| Role | Family | Weight | Website token |
|:--|:--|:--|:--|
| Wordmark, headings | Rubik | 600 (navigation 500) | `--font-brand` |
| Body | Public Sans | 400, 700 | `--font-body` |
| Fallback | system-ui stack | n/a | `--font-system` |

Both families are Google Fonts under the SIL Open Font License.

- **In SVG assets**, convert text to outlines. GitHub serves README images from a sandbox that cannot load web fonts, so live text would fall back to a system font. `scripts/generate-assets.py` does this conversion.
- **In Markdown**, GitHub controls the fonts. Express hierarchy through structure (headings, tables, short lists), not styling.
- **Eyebrows** (small labels above headings) use Public Sans Bold in uppercase with wide tracking, in the accent color.

## Banner specification

| Property | Value |
|:--|:--|
| Files | `profile/assets/banner-light.svg`, `profile/assets/banner-dark.svg` |
| Canvas | 1280 × 320 viewBox, 12 px corner radius, 1 px border (`--gray-800`) |
| Background | `--gray-999` (`#ffffff` light, `#090b11` dark), flat |
| Left block | Accent rule 32 × 3 → eyebrow "OPERATIONAL DIGITAL TWINS" (Public Sans 700, 15 px) → wordmark (Rubik 600, 68 px) → tagline (Public Sans 400, 26 px) |
| Left margin | 88 px; the tagline must end before x = 720 |
| Motif | Two event tracks, *observed* and *twin*, joined by dotted sync lines up to a dashed "now" marker. The twin track continues past "now" with hollow markers. It illustrates replaying a real day and seeing the day before it happens. It shows no data. |
| Accessibility | `role="img"` and a `<title>` with the full alt text. The README `<img>` carries the same alt text. |
| Size | Roughly 35 KB each, with no raster images and no external references |

Do not add stock imagery, technology logos, performance numbers or animation to the banner.

## Light and dark mode

- The profile README chooses a banner with `<picture>` and `prefers-color-scheme`, which follows the viewer's GitHub theme.
- Each banner has its own fixed colors. Neither depends on CSS media queries inside the SVG, because GitHub's theme and the operating system's theme can differ.
- `logo.svg` does use an internal media query. That suits uses outside GitHub, but it should not be the only logo inside a README.

## Voice and terminology

The website copy is plain, concrete and focused on the operator.

**Do**

- Name the operation and the thing being measured: waits, truck turns, detention, pallets on the dock, days that end on time.
- Use the website's terms: *operational digital twin*, *twin*, *scenario*, *calibrate*, *replay*, *assess, connect, model, optimize, operate*.
- Keep sentences short and active.
- Label demo or synthetic results as such. The website says "results from our demo twins, not client results."
- Keep established capabilities and research separate.

**Avoid**

- Generic claims such as *innovative*, *transformational*, *AI-powered*, *cutting-edge* or *world-class*.
- Performance metrics that are not on the website, together with its caveat.
- Decorative emoji, badge walls and technology logo grids.
- Presenting internal or exploratory work as a product.
- Naming clients without written permission.

| Prefer | Instead of |
|:--|:--|
| operational digital twin | AI digital twin platform |
| test changes before you make them | unlock insights |
| calibrated to real days | highly accurate |
| clinics, cold storage, 3PL | enterprises, verticals |
