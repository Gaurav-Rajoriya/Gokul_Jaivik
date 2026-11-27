# Gokul Jaivik Utpad — Website

A static, bilingual (English / हिन्दी) enquiry website: plain HTML, CSS and vanilla JavaScript with GSAP, ScrollTrigger and Lenis. No framework, no build step needed to run it, no prices, no e-commerce.

## 1. Run it
Open a terminal in this folder:

    python3 -m http.server 8000      # then visit http://localhost:8000

Use a local server rather than double-clicking the files: the form and fonts need `http(s)://`.
To deploy, upload the whole folder to any static host (Netlify, Vercel, GitHub Pages, cPanel...).

## 2. Add the business details (ONE file): `js/config.js`
| Setting | What it does |
|---|---|
| `businessEmail` | **Required.** Address that receives enquiries. While empty, the form shows "email not configured". |
| `formMode` | `"ajax"` (in-page success message, default) or `"redirect"` (FormSubmit's own captcha + thank-you page). |
| `phone`, `address` | Optional. Replace the "to be added" placeholders in the footer and Contact page. |
| `formsubmitAlias` | Optional. After activation FormSubmit gives a random alias; paste it to keep the email out of the page source. |

### FormSubmit activation (one time)
1. Put the email in `js/config.js` and deploy the site (AJAX mode needs a real `https://` origin, not `file://`).
2. Submit the contact form once. FormSubmit emails an **activation link** to that address; click it. Check spam.
3. Enquiries then arrive as a table email. The visitor's email is the Reply-To.
Spam protection: hidden honeypot field (bots are silently ignored) plus FormSubmit's captcha in `"redirect"` mode.

## 3. Before going live
- Replace `YOUR-DOMAIN.example` with the real domain in all pages, `sitemap.xml` and `robots.txt`:
  `grep -rl YOUR-DOMAIN.example . | xargs sed -i 's#YOUR-DOMAIN.example#www.yourdomain.com#g'`
- Add the owner's real founding story on About (marked placeholder there). Nothing was invented.
- Add real farm / cane-field / process photos to `journey.html` (a dashed placeholder marks the spot) and the gallery.

## 4. Editing text and languages
All copy lives in `_build/strings.py` (English + Hindi side by side). After editing run:

    cd _build && python3 build.py

This regenerates every HTML page and `js/translations.js`. (You can also edit `js/translations.js` directly for small Hindi fixes, but a rebuild will overwrite it.) Elements carry `data-i18n="key"`; `js/language.js` swaps them, stores the choice in `localStorage` and updates title/meta.

## 5. Structure
    index, about, products, product-*.html (5), journey, gallery, certificates, contact .html
    css/  style.css (tokens, base) · pages.css · animations.css · responsive.css
    js/   config · translations · language · navigation · animations · gallery · contact · main
    assets/images/{hero,products,gallery,certificates,company,originals}   (WebP + JPG/PNG, originals untouched)
    js/sliders.js   (products / certificates / gallery sliders)

## 6. Things you need to check (important)
- **Image mapping is my assumption.** p2 → Organic Jaggery, p3 → Granular Jaggery, p5 → Jaggery Powder. Swap in `_build/lib.py` (`PRODUCTS`) if wrong.
- **p3 label error:** the English line on that jaggery tray reads "Gokul Organic **Desi Ghee**". Please correct the label/photo; the site cannot fix text inside a photo.
- **Nutrition tables on p2/p3/p5 are garbled** (generated-looking text). The site never repeats those figures. Consider replacing the photos.
- Gallery images 6, 7, 8 are small (under 500 px wide); they are shown at natural proportions, never stretched.
- `certificate-5` is a low-resolution duplicate of `certificate-2`; it is kept in the folder but unused.
- The certificates are participation / training / appreciation documents. The site labels them as such and does not call them quality certifications. No PGS-India certificate document or number was supplied; only the mark on the logo and labels is shown.
- The visible text on product pages is limited to what the photos and certificates support (no weights, nutrition, health or medical claims).

## 7. Testing performed vs. not performed
Done (headless Chromium): all 12 pages at 1920, 1440, 1366, 1024, 768, 430, 375, 320 px with no horizontal overflow, no broken images, no console errors; English/Hindi switching, persistence across pages and no untranslated visible text on every page; form validation, loading state, success/error paths and honeypot (FormSubmit mocked); gallery filter and lightbox (mouse, arrows, Esc); mobile menu; reduced-motion; animation code run against stand-in GSAP objects with no errors.
**Not done:** the sandbox had no internet, so real GSAP / ScrollTrigger / Lenis and the Google Fonts could not load, and no real FormSubmit email was sent. Please do the manual pass below on the live site.

Manual checklist: preloader and hero entrance play once; scrolling feels smooth; headings reveal; Hindi text renders in Tiro Devanagari/Hind; submit a real enquiry and click the FormSubmit activation email; test on a real phone; try with "reduce motion" enabled in the OS.

## 8. Accessibility & performance notes
Skip link, keyboard-operable menu/lightbox (focus trap, Esc), visible focus rings, labelled form with live error text, `prefers-reduced-motion` support, WebP with JPG fallback, explicit image width/height, lazy loading below the fold. If the animation CDNs fail, the page falls back to fully visible static content.


## 9. Refinement pass: what changed and how to maintain it
**Logo (one file controls every placement):** navbar, mobile menu, footer, preloader, Why-Choose-Us badge, About and Certificates pages all load `assets/images/company/logo.png` (+ `logo.webp`) through the single `logo()` helper in `_build/lib.py`. To change the logo, overwrite those two files (keep the transparent background, width about 600 px) and, if you edit pages, re-run `python3 build.py`. The file currently in the project is the PGS-India emblem from your first ZIP, whose caption has a **red** outline. The yellow-outline logo was not included in the uploads, so it still needs to be dropped in as `logo.png`/`logo.webp`. Nothing was recoloured or redrawn.

**Hero image:** `assets/images/hero/home-hero.webp` (1400 px) and `home-hero-760.webp`, made from your `home_image.png` (original kept in `originals/`). Proportions are never altered. To replace it, overwrite those files and keep the 1400x933 shape, or update the width/height in `home()` in `_build/pages.py`.

**Sliders:** `data-autoplay="4200"` on each slider is the delay in ms (set in `slider(...)` calls in `_build/pages.py`). They loop seamlessly, pause on hover/focus/touch and via the pause button, honour reduced-motion (no autoplay), and have no scrollbar because they are transform-based, not scroll containers. Products show 4 cards (desktop), 3, 2 and 1; certificates and gallery show 3, 2 and 1.

**Achievements:** only counted facts are shown: 5 certificates/letters, 2 government trainings (2021 and 2022), 3 fairs/expos in 2026, 5 products, plus a dated milestone list. Client numbers and years in business were NOT supplied, so they are not shown. Send verified figures to add them.

**Images not added:** no Unsplash photographs were used. The brief allowed one only if it could be verified, and I could not verify any offline; the Why-Choose-Us image is your own organic jaggery photo instead.
