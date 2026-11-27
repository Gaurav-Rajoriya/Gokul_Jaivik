import html, json
from strings import S
E = lambda s: html.escape(s, quote=True)
def tx(k): return E(S[k]["en"])
def t(k, tag="span", cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-i18n="{k}"{(" "+extra) if extra else ""}>{tx(k)}</{tag}>'
def at(attr, k): return f'{attr}="{tx(k)}" data-i18n-attr="{attr}:{k}"'

IMG = {  # base path -> (w,h) of the web copy (original proportions)
 "products/desi-ghee":(1086,1045),"products/organic-jaggery":(1200,960),"products/granular-jaggery":(1200,960),
 "products/sugar-cane":(736,737),"products/jaggery-powder":(1156,1360),
 "gallery/gallery-1":(1071,674),"gallery/gallery-2":(1020,680),"gallery/gallery-3":(749,482),"gallery/gallery-4":(668,469),
 "gallery/gallery-5":(616,436),"gallery/gallery-6":(439,502),"gallery/gallery-7":(422,301),"gallery/gallery-8":(378,441),
 "certificates/certificate-1":(996,702),"certificates/certificate-2":(982,716),"certificates/certificate-3":(843,683),
 "certificates/certificate-4":(1047,811),"certificates/certificate-6":(379,537),
}
def pic(base, alt_key=None, cls="", loading="lazy", sizes="100vw", prefix="", style="", extra=""):
    w,h = IMG[base]
    alt = at("alt", alt_key) if alt_key else 'alt=""'
    pre = prefix
    return (f'<picture><source type="image/webp" srcset="{pre}assets/images/{base}.webp" sizes="{sizes}">'
            f'<img src="{pre}assets/images/{base}.jpg" width="{w}" height="{h}" {alt} loading="{loading}" decoding="async"'
            f'{(" class=%s" % chr(34)+cls+chr(34)) if cls else ""}{(" style=%s" % chr(34)+style+chr(34)) if style else ""} {extra}></picture>')

PRODUCTS = [  # slug, nameKey, descKey, image, theme
 ("desi-ghee","p.ghee","pd.ghee","products/desi-ghee","ghee"),
 ("granular-jaggery","p.granular","pd.granular","products/granular-jaggery","granular"),
 ("organic-jaggery","p.organic","pd.organic","products/organic-jaggery","organic"),
 ("jaggery-powder","p.powder","pd.powder","products/jaggery-powder","powder"),
 ("sugar-cane","p.cane","pd.cane","products/sugar-cane","cane"),
]
NAV = [("index.html","nav.home"),("about.html","nav.about"),("products.html","nav.products"),
       ("journey.html","nav.journey"),("gallery.html","nav.gallery"),("certificates.html","nav.certs"),("contact.html","nav.contact")]




def page(fname, title_k, desc_k, body, solid=False, body_class="", extra_head="", scripts=""):
    canon = f"https://gokuljaivikutpad.com/{'' if fname=='index.html' else fname}"
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title data-i18n="{title_k}">{tx(title_k)}</title>
<meta name="description" content="{tx(desc_k)}" data-i18n-attr="content:{desc_k}">
<meta name="theme-color" content="#183D2B">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Gokul Jaivik Utpad">
<meta property="og:title" content="{tx(title_k)}"><meta property="og:description" content="{tx(desc_k)}">
<meta property="og:image" content="https://gokuljaivikutpad.com/assets/images/products/desi-ghee.jpg"><meta property="og:url" content="{canon}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/icons/favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Hind:wght@400;500;600&family=Inter:wght@400;500;600&family=Tiro+Devanagari+Hindi&display=swap">
<link rel="stylesheet" href="css/style.css"><link rel="stylesheet" href="css/pages.css"><link rel="stylesheet" href="css/animations.css"><link rel="stylesheet" href="css/responsive.css">
<script>document.documentElement.className="js";setTimeout(function(){{if(!window.__gjuReady)document.documentElement.classList.add("no-anim")}},6000);try{{var l=localStorage.getItem("gju-lang");if(l==="hi")document.documentElement.lang="hi"}}catch(e){{}}</script>
{extra_head}
</head>
<body class="{body_class}" data-page="{fname}">
<a class="skip" href="#main" data-i18n="skip">{tx("skip")}</a>
<div class="preloader" id="preloader" aria-hidden="true"><div class="preloader__in">{logo("preloader__logo",loading="eager",decor=True)}<div class="preloader__name"><span data-i18n="brand">{tx("brand")}</span></div><div class="preloader__bar"><i></i></div></div></div>
<div class="wipe" id="wipe" aria-hidden="true"></div>
{header(fname, solid)}
<main id="main">
{body}
</main>
{footer()}
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js" defer></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js" defer></script>
<script src="js/config.js" defer></script><script src="js/translations.js" defer></script><script src="js/language.js" defer></script>
<script src="js/navigation.js" defer></script><script src="js/animations.js" defer></script><script src="js/gallery.js" defer></script>{scripts}<script src="js/main.js" defer></script>
</body></html>'''


def page_hero(title_k, sub_k, crumbs=None, img=None, cls=""):
    cr=""
    if crumbs:
        cr='<nav class="crumbs" aria-label="Breadcrumb"><ol>'+"".join(
            (f'<li><a href="{h}">{t(k)}</a></li>' if h else f'<li aria-current="page">{t(k)}</li>') for h,k in crumbs)+'</ol></nav>'
    bg = f'<div class="phero__bg">{pic(img,None,loading="eager",sizes="100vw")}</div>' if img else ""
    return f'''<section class="phero on-dark {cls}">{bg}<div class="wrap phero__in">{cr}<h1 data-split data-i18n="{title_k}">{tx(title_k)}</h1>{t(sub_k,"p","lead")}</div></section>'''


LOGO_SRC = "assets/images/company/logo"      # the ONE official logo file (logo.png / logo.webp). Swap this file to change every placement.
def logo(cls="", loading="lazy", decor=False, prefix=""):
    alt = 'alt=""' if decor else at("alt", "brand")
    return (f'<picture><source type="image/webp" srcset="{prefix}{LOGO_SRC}.webp"><img class="logo {cls}" src="{prefix}{LOGO_SRC}.png" '
            f'width="600" height="562" {alt} loading="{loading}" decoding="async"></picture>')

def edge_color(path):
    """Average colour of an image's border: used as the fill behind contained product photos so nothing is cropped or stretched."""
    import os
    from PIL import Image
    p = os.path.join(os.path.dirname(__file__), "..", path)
    im = Image.open(p).convert("RGB"); w, h = im.size; px = im.load(); pts = []
    for x in range(0, w, max(1, w // 40)): pts += [px[x, 2], px[x, h - 3]]
    for y in range(0, h, max(1, h // 40)): pts += [px[2, y], px[w - 3, y]]
    r, g, b = (sum(c[i] for c in pts) // len(pts) for i in range(3)); return f"#{r:02x}{g:02x}{b:02x}"

def header(page, solid=False):
    items=[]
    for href,k in NAV:
        cur = ' aria-current="page"' if href==page or (href=="products.html" and page.startswith("product-")) else ""
        if href=="products.html":
            dd="".join(f'<li><a href="product-{s}.html">{pic(img,None,loading="lazy",sizes="36px")}{t(nk)}</a></li>' for s,nk,dk,img,th in PRODUCTS)
            items.append(f'<li class="has-dd"><a class="nl" href="products.html"{cur} data-i18n="{k}">{tx(k)}</a>'
                         f'<button class="dd-toggle" aria-expanded="false" aria-label="{tx("nav.products")}" data-i18n-attr="aria-label:nav.products" type="button"><svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></button>'
                         f'<ul class="dd">{dd}<li><a href="products.html">{t("cta.viewall")}</a></li></ul></li>')
        else:
            items.append(f'<li><a class="nl" href="{href}"{cur} data-i18n="{k}">{tx(k)}</a></li>')
    return f'''<header class="hdr{' hdr--solid' if solid else ''}" id="hdr">
<div class="hdr__in">
<a class="brand" href="index.html">{logo("brand__logo",loading="eager")}<span class="brand__txt"><span data-i18n="brand">{tx("brand")}</span><small data-i18n="brand.tag">{tx("brand.tag")}</small></span></a>
<nav class="nav" id="nav" aria-label="Main"><ul>{"".join(items)}</ul>
<div class="lang" role="group" aria-label="Language"><button type="button" data-lang="en" aria-pressed="true">EN</button><button type="button" data-lang="hi" aria-pressed="false" lang="hi">हिन्दी</button></div></nav>
<button class="burger" id="burger" aria-expanded="false" aria-controls="nav" aria-label="{tx("menu")}" data-i18n-attr="aria-label:menu" type="button"><i></i><i></i></button>
</div></header>'''

def footer():
    prods="".join(f'<li><a href="product-{s}.html">{t(nk)}</a></li>' for s,nk,dk,img,th in PRODUCTS)
    nav="".join(f'<li><a href="{h}">{t(k)}</a></li>' for h,k in NAV)
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr__grid">
<div class="ftr__about"><a class="brand" href="index.html" aria-label="{tx("brand")}">{logo("ftr__logo")}</a><p>{t("ftr.about")}</p></div>
<div><h3>{t("ftr.explore")}</h3><ul>{nav}</ul></div>
<div><h3>{t("ftr.products")}</h3><ul>{prods}</ul></div>
<div><h3>{t("ftr.contact")}</h3><ul><li class="ph" id="ftr-email">{t("ftr.email")}</li><li class="ph" id="ftr-phone">{t("ftr.phone")}</li><li class="ph" id="ftr-addr">{t("ftr.addr")}</li><li>{t("ftr.owner")}</li></ul>
<h3 style="margin-top:1.6rem">{t("ftr.lang")}</h3><div class="lang" role="group" aria-label="Language"><button type="button" data-lang="en" aria-pressed="true">EN</button><button type="button" data-lang="hi" aria-pressed="false" lang="hi">हिन्दी</button></div></div>
</div>
<p class="ftr__brand" data-brand data-i18n="brand">{tx("brand")}</p>
<div class="ftr__bar"><span>{t("ftr.rights")}</span><span>{t("ftr.nopay")}</span></div>
</div></footer>'''

def cta_band(title_k="h.enq.title", p_k="h.enq.p"):
    return f'''<section class="cta-band on-dark sec"><div class="wrap cta-band__in"><span class="eyebrow">{t("eyebrow.enquiry")}</span><h2 data-split data-i18n="{title_k}">{tx(title_k)}</h2>{t(p_k,"p","lead")}
<a class="btn btn--gold" href="contact.html"><span data-i18n="cta.enquire">{tx("cta.enquire")}</span><span class="arr" aria-hidden="true">→</span></a></div>
<svg class="cta-band__leaf" viewBox="0 0 300 300" aria-hidden="true"><path d="M20 290C20 150 90 60 280 20c0 150-80 250-260 270z" fill="none" stroke="#C5A15B" stroke-width="1.2" opacity=".5"/><path d="M20 290C80 190 160 110 280 20" fill="none" stroke="#C5A15B" stroke-width="1.2" opacity=".5"/></svg></section>'''
