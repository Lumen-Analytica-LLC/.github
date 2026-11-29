# Profile Maintenance

How to keep the GitHub organization profile at [github.com/Lumen-Analytica-LLC](https://github.com/Lumen-Analytica-LLC) accurate and consistent with [lumenanalytica.io](https://lumenanalytica.io).

## How the profile works

GitHub renders `profile/README.md` from the **default branch** of this repository on the organization's public landing page. Changes on other branches are not visible there until they are merged.

```text
.github/
├── profile/
│   ├── README.md              # rendered on the organization page
│   └── assets/                # banners and wordmark, referenced by relative path
├── docs/
│   ├── BRAND_GUIDELINES.md    # colors, type, voice, banner spec
│   └── PROFILE_MAINTENANCE.md # this file
├── scripts/
│   ├── generate-assets.py     # builds the SVG assets
│   └── requirements.txt       # build-time Python packages
└── README.md                  # describes this repository
```

## Making a change

1. Branch from `main` (`git switch -c profile/<short-description>`).
2. Edit the files, then run the checks in [Validation](#validation).
3. Open a pull request. The **Files changed → rich diff** view shows the Markdown rendering. Because assets are referenced by relative path, the banner preview works on the branch too.
4. After the merge, check the live organization page in both themes.

## Updating messaging

The website is the source of truth for positioning, taglines and services.

1. Read the current website copy. In the website repository, `src/i18n/home.ts` and `src/i18n/approach.ts` hold most of it.
2. Update `profile/README.md`. Reuse the website's phrasing where it fits, and do not add services, industries or claims the website does not make.
3. If the tagline or eyebrow changed, also update `EYEBROW`, `TAGLINE` and `ALT` in `scripts/generate-assets.py`, regenerate the assets, and update the `<img alt>` in the README to match.
4. Update the *Identity* table and the "Last verified" line in `docs/BRAND_GUIDELINES.md`.

Keep the README in two tiers:

- **Established capabilities** cover only what is delivered to clients today, which in practice means what the website offers.
- **Applied research** covers internal or exploratory work. Move an item up only when it is offered to clients.

## Adding or removing a featured repository

Only **public** repositories belong in the Repositories table, because links to private repositories return 404 for visitors.

To add one:

1. Confirm it is public, has a README, and has a one-line description in its GitHub **About** field.
2. Pick a domain. Use an existing domain where possible: Digital Twins, Data Engineering, Operations Research, Applied Research, Engineering Operations. Add a new domain only when a repository needs it.
3. Write a factual description of what the code does. Do not describe what it might do later.
4. Set **Status** to one of the following, using whichever you can verify:

   | Status | Meaning |
   |:--|:--|
   | In production | Deployed and in use, for example behind lumenanalytica.io |
   | Maintained | Actively kept current, but not a deployed service |
   | Prototype | Works, but its interfaces and behavior may change |
   | Research | Exploratory, with no stability expectations |
   | Archived | Kept for reference only |

5. Consider pinning it: organization page → **Customize pins**. Up to 6 repositories can be pinned.

To remove one, delete its table row, unpin it, and, if it is retired, archive it on GitHub instead of deleting it.

## Regenerating visual assets

The SVGs are generated. Do not hand-edit them, because the next run will overwrite your changes.

```bash
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements.txt
.venv/bin/python scripts/generate-assets.py
```

- On first run the script downloads Rubik and Public Sans from the Google Fonts repository into `scripts/.font-cache/`, which is git-ignored.
- Colors are set in the `THEMES` dictionary and copy in the constants at the top of the script. Both cite their source in the website repository.
- The layout lives in `banner()`. If you change text sizes, the script checks that the tagline does not run into the motif.
- To change the logo, edit `logo()`. If an official pictorial mark is approved, add its master SVG to `profile/assets/` and update `docs/BRAND_GUIDELINES.md`.

## Validation

Run these from the repository root before opening a pull request.

**SVG well-formed and self-contained**

```bash
for f in profile/assets/*.svg; do xmllint --noout "$f"; done
grep -l 'href=\|<image\|@import\|url(' profile/assets/*.svg   # expect no output
```

**Visual check in both themes** (requires `librsvg`, available through `brew install librsvg`)

```bash
rsvg-convert -w 1280 profile/assets/banner-light.svg -o /tmp/banner-light.png
rsvg-convert -w 1280 profile/assets/banner-dark.svg  -o /tmp/banner-dark.png
```

**Links resolve**

```bash
grep -oE 'https://[^ )">]+' profile/README.md | sort -u | while read -r u; do
  printf '%s %s\n' "$(curl -s -o /dev/null -w '%{http_code}' -L -A 'Mozilla/5.0' "$u")" "$u"
done
```

Every link should return `200`. X sometimes returns `403` to scripts, so open that link in a browser to confirm it.

**On GitHub, after merge**

- Open the organization page while signed in. Switch between light and dark (**Settings → Appearance**) and confirm the matching banner appears.
- Open the page in a private window to see what a signed-out visitor sees.
- Check a narrow window or a phone. The banner scales to the column width and the tables scroll horizontally.

## Keeping GitHub aligned with the website

Review the profile against the website at least quarterly, and whenever the website's positioning, services or contact details change.

- [ ] The tagline and eyebrow in the banner match the website home page.
- [ ] The industries and five stages match the home and approach pages.
- [ ] The contact email, booking link and social links match `src/config/contact.ts` and `src/components/Nav.astro`.
- [ ] Colors and fonts match `src/styles/global.css` and `MainHead.astro`.
- [ ] Every featured repository is still public and its status is still accurate.
- [ ] Nothing labeled as research has become a product, and nothing labeled as a product has been withdrawn.
- [ ] The organization settings (description, website URL, location, email, avatar) are consistent. These are changed under **Organization → Settings → Profile**, not in this repository.
