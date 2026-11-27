from lib import *

CERTS=[(1,"certificates/certificate-1"),(2,"certificates/certificate-2"),(3,"certificates/certificate-3"),(4,"certificates/certificate-4"),(6,"certificates/certificate-6")]
GAL=[("products","products/desi-ghee","p.ghee"),("products","products/granular-jaggery","p.granular"),("products","products/organic-jaggery","p.organic"),
     ("products","products/jaggery-powder","p.powder"),("products","products/sugar-cane","p.cane"),
     ("training","gallery/gallery-1","c.g1"),("training","gallery/gallery-2","c.g2"),
     ("events","gallery/gallery-4","c.g4"),("events","gallery/gallery-3","c.g3"),("events","gallery/gallery-6","c.g6"),
     ("events","gallery/gallery-8","c.g8"),("events","gallery/gallery-5","c.g5"),("events","gallery/gallery-7","c.g7")]+\
    [("certs",b,f"ce.{n}.n") for n,b in CERTS]

def lb(base,capk,extra=""):
    w,h=IMG[base]
    return f'data-lb="assets/images/{base}.jpg" data-lb-w="{w}" data-lb-h="{h}" data-lb-cap="{capk}" {extra}'

def arrow(): return '<span class="arr" aria-hidden="true">→</span>'


def about():
    vals="".join(f'<li data-reveal><span>0{i}</span><strong data-i18n="a.v{i}">{tx(f"a.v{i}")}</strong></li>' for i in range(1,5))
    certs="".join(f'<button type="button" class="gp" {lb(b,f"ce.{n}.n","data-lb-group=about")} data-reveal>{pic(b,f"ce.{n}.n",sizes="(min-width:900px) 18vw,45vw")}</button>' for n,b in CERTS[:4])
    body=f'''{page_hero("a.hero.t","a.hero.p",img="products/organic-jaggery",cls="phero--img")}
<section class="sec"><div class="wrap split"><div><span class="eyebrow">01</span><h2 data-split data-i18n="a.intro.t">{tx("a.intro.t")}</h2></div><div>{t("a.intro.p1","p","lead")}{t("a.intro.p2","p")}</div></div></section>
<section class="sec on-beige"><div class="wrap split split--img"><div class="reveal-img">{pic("gallery/gallery-4","c.g4",sizes="(min-width:900px) 45vw,90vw")}</div><div><span class="eyebrow">02</span><h2 data-split data-i18n="a.story.t">{tx("a.story.t")}</h2>{t("a.story.p1","p","lead")}{t("a.story.p2","p")}<p><span class="ph-note" data-i18n="ct.ph">{tx("ct.ph")}</span></p></div></div></section>
<section class="sec vm"><div class="wrap vm__grid"><div class="vm__a on-dark"><span class="eyebrow">03</span><h2 data-i18n="a.vision.t">{tx("a.vision.t")}</h2>{t("a.vision.p","p","lead")}</div><div class="vm__b"><span class="eyebrow">04</span><h2 data-i18n="a.mission.t">{tx("a.mission.t")}</h2>{t("a.mission.p","p","lead")}</div></div></section>
<section class="sec"><div class="wrap"><span class="eyebrow">05</span><h2 data-split data-i18n="a.values.t">{tx("a.values.t")}</h2><ul class="vals">{vals}</ul></div></section>
<section class="sec on-dark"><div class="wrap split"><div><span class="eyebrow">06</span><h2 data-split data-i18n="a.qual.t">{tx("a.qual.t")}</h2></div><div>{t("a.qual.p1","p","lead")}{t("a.qual.p2","p")}{logo("logo--md")}</div></div></section>
<section class="sec heri"><div class="heri__bg" data-parallax="1.2">{pic("products/sugar-cane",None,sizes="40vw")}</div><div class="wrap"><span class="eyebrow">07</span><h2 data-split data-i18n="a.heri.t">{tx("a.heri.t")}</h2>{t("a.heri.p","p","lead")}</div></section>
{achievements()}
<section class="sec"><div class="wrap"><span class="eyebrow">09</span><h2 data-split data-i18n="a.cert.t">{tx("a.cert.t")}</h2><div class="gp-row">{certs}</div><p style="margin-top:1.5rem"><a class="link-u" href="certificates.html"><span data-i18n="cta.certs">{tx("cta.certs")}</span>{arrow()}</a></p></div></section>
{cta_band()}'''
    return page("about.html","a.title","a.desc",body)

def products():
    rows=""
    for i,(s,nk,dk,img,th) in enumerate(PRODUCTS):
        rows+=f'''<article class="prow prow--{th} {'prow--rev' if i%2 else ''}" data-reveal><a class="prow__img" href="product-{s}.html" style="aspect-ratio:{IMG[img][0]}/{IMG[img][1]}" tabindex="-1" aria-hidden="true">{pic(img,None,sizes="(min-width:900px) 45vw,90vw")}</a>
<div class="prow__txt"><span class="prow__n">0{i+1}</span><h2 data-i18n="{nk}">{tx(nk)}</h2>{t(dk,"p","lead")}<a class="btn" href="product-{s}.html"><span data-i18n="cta.details">{tx("cta.details")}</span>{arrow()}</a></div></article>'''
    body=f'''{page_hero("pl.hero.t","pl.hero.p")}<section class="prows">{rows}</section>
<section class="sec on-beige"><div class="wrap split"><div><h2 data-split data-i18n="pl.help.t">{tx("pl.help.t")}</h2></div><div>{t("pl.help.p","p","lead")}<a class="btn" href="contact.html"><span data-i18n="cta.enquire">{tx("cta.enquire")}</span>{arrow()}</a></div></div></section>'''
    return page("products.html","pl.title","pl.desc",body)

# --- product detail pages
PD={
 "desi-ghee":dict(pre="g",th="ghee",nk="p.ghee",img="products/desi-ghee",hero="split"),
 "granular-jaggery":dict(pre="gr",th="granular",nk="p.granular",img="products/granular-jaggery",hero="diag"),
 "organic-jaggery":dict(pre="o",th="organic",nk="p.organic",img="products/organic-jaggery",hero="full"),
 "jaggery-powder":dict(pre="jp",th="powder",nk="p.powder",img="products/jaggery-powder",hero="tall"),
 "sugar-cane":dict(pre="sc",th="cane",nk="p.cane",img="products/sugar-cane",hero="center"),
}
def product(slug):
    d=PD[slug]; p=d["pre"]; img=d["img"]
    rel="".join(f'<a class="rel" href="product-{s}.html"><span class="rel__img" style="aspect-ratio:{IMG[im][0]}/{IMG[im][1]}">{pic(im,None,sizes="(min-width:900px) 22vw,45vw")}</span><span data-i18n="{nk}">{tx(nk)}</span></a>' for s,nk,dk,im,th in PRODUCTS if s!=slug)[:100000]
    # pick 3 related, rotating
    others=[x for x in PRODUCTS if x[0]!=slug]; idx=[x[0] for x in PRODUCTS].index(slug)
    others=[PRODUCTS[(idx+k)%5] for k in (1,2,3)]
    rel="".join(f'<a class="rel" href="product-{s}.html"><span class="rel__img" style="aspect-ratio:{IMG[im][0]}/{IMG[im][1]}">{pic(im,None,sizes="(min-width:900px) 22vw,45vw")}</span><span data-i18n="{nk}">{tx(nk)}</span></a>' for s,nk,dk,im,th in others)
    chars="".join(f'<li data-reveal>{t(f"{p}.c{i}")}</li>' for i in (1,2,3))
    crumbs=[("index.html","crumb.home"),("products.html","crumb.products"),(None,d["nk"])]
    cr='<nav class="crumbs" aria-label="Breadcrumb"><ol>'+"".join((f'<li><a href="{h}">{t(k)}</a></li>' if h else f'<li aria-current="page">{t(k)}</li>') for h,k in crumbs)+'</ol></nav>'
    hero=f'''<section class="pdh pdh--{d["hero"]} theme-{d["th"]}"><div class="wrap pdh__in">
<div class="pdh__txt">{cr}<h1 data-split data-i18n="{d["nk"]}">{tx(d["nk"])}</h1><p class="pdh__tag" data-i18n="{p}.tag">{tx(f"{p}.tag")}</p><a class="btn btn--gold" href="contact.html?product={slug}"><span data-i18n="cta.enquire">{tx("cta.enquire")}</span>{arrow()}</a></div>
<div class="pdh__img reveal-img" style="aspect-ratio:{IMG[img][0]}/{IMG[img][1]}">{pic(img,d["nk"],loading="eager",sizes="(min-width:900px) 46vw,92vw")}</div></div></section>'''
    body=f'''{hero}
<section class="sec theme-{d["th"]}-soft"><div class="wrap split"><div><span class="eyebrow" data-i18n="pp.intro">{tx("pp.intro")}</span><h2 data-split data-i18n="{d["nk"]}">{tx(d["nk"])}</h2></div><div>{t(f"{p}.p1","p","lead")}{t(f"{p}.p2","p")}</div></div></section>
<section class="sec"><div class="wrap split"><div><span class="eyebrow" data-i18n="pp.chars">{tx("pp.chars")}</span><ul class="chars">{chars}</ul></div>
<div><span class="eyebrow" data-i18n="pp.info">{tx("pp.info")}</span><dl class="spec"><div><dt data-i18n="pp.k.name">{tx("pp.k.name")}</dt><dd data-i18n="{d["nk"]}">{tx(d["nk"])}</dd></div><div><dt data-i18n="pp.k.pack">{tx("pp.k.pack")}</dt><dd data-i18n="{p}.pack">{tx(f"{p}.pack")}</dd></div><div><dt data-i18n="pp.k.label">{tx("pp.k.label")}</dt><dd data-i18n="{p}.lab">{tx(f"{p}.lab")}</dd></div><div><dt data-i18n="pp.k.sizes">{tx("pp.k.sizes")}</dt><dd data-i18n="pp.v.sizes">{tx("pp.v.sizes")}</dd></div><div><dt data-i18n="pp.k.prices">{tx("pp.k.prices")}</dt><dd data-i18n="pp.v.prices">{tx("pp.v.prices")}</dd></div></dl>{t("pp.note","p","small")}</div></div></section>
<section class="sec on-beige"><div class="wrap"><span class="eyebrow" data-i18n="pp.photo">{tx("pp.photo")}</span><div class="pp-photos"><button type="button" class="gp" {lb(img,d["nk"],"data-lb-group=pd")}>{pic(img,d["nk"],sizes="(min-width:900px) 40vw,90vw")}</button><button type="button" class="gp" {lb("gallery/gallery-4","c.g4","data-lb-group=pd")}>{pic("gallery/gallery-4","c.g4",sizes="(min-width:900px) 40vw,90vw")}</button></div></div></section>
<section class="sec on-dark pcta"><div class="wrap pcta__in"><div><h2 data-split data-i18n="pp.cta.t">{tx("pp.cta.t")}</h2>{t("pp.cta.p","p","lead")}</div><a class="btn btn--gold" href="contact.html?product={slug}"><span data-i18n="cta.enquire">{tx("cta.enquire")}</span>{arrow()}</a></div></section>
<section class="sec"><div class="wrap"><h2 data-i18n="related">{tx("related")}</h2><div class="rels">{rel}</div></div></section>'''
    return page(f"product-{slug}.html",f"{p}.title",f"{p}.desc",body,solid=True,body_class=f"pdp theme-{d['th']}")


def certificates():
    rows=""
    order=[(1,"certificates/certificate-1"),(6,"certificates/certificate-6"),(2,"certificates/certificate-2"),(3,"certificates/certificate-3"),(4,"certificates/certificate-4")]
    for i,(n,b) in enumerate(order):
        rows+=f'''<article class="crow {'crow--rev' if i%2 else ''}" data-reveal><button type="button" class="crow__img" {lb(b,f"ce.{n}.n","data-lb-group=cert")} aria-label="{tx("cta.view")}" data-i18n-attr="aria-label:cta.view" style="max-width:{min(IMG[b][0],720)}px">{pic(b,f"ce.{n}.n",sizes="(min-width:900px) 45vw,90vw")}</button>
<div class="crow__txt"><h2 data-i18n="ce.{n}.n">{tx(f"ce.{n}.n")}</h2><dl class="spec"><div><dt data-i18n="ce.issuer">{tx("ce.issuer")}</dt><dd data-i18n="ce.{n}.i">{tx(f"ce.{n}.i")}</dd></div><div><dt data-i18n="ce.date">{tx("ce.date")}</dt><dd data-i18n="ce.{n}.d">{tx(f"ce.{n}.d")}</dd></div><div><dt data-i18n="ce.type">{tx("ce.type")}</dt><dd data-i18n="ce.{n}.t">{tx(f"ce.{n}.t")}</dd></div></dl></div></article>'''
    tl=[(2021,4),(2022,3),(2026,2),(2026,6),(2026,1)]
    tls="".join(f'<li data-reveal><b>{y}</b><div><strong data-i18n="ce.{n}.n">{tx(f"ce.{n}.n")}</strong><span data-i18n="ce.{n}.d">{tx(f"ce.{n}.d")}</span></div></li>' for y,n in tl)
    body=f'''{page_hero("ce.hero.t","ce.hero.p")}
<section class="sec"><div class="wrap"><p class="notice" data-i18n="ce.disc">{tx("ce.disc")}</p></div><div class="wrap crows">{rows}</div></section>
<section class="sec on-beige"><div class="wrap split"><div><h2 data-split data-i18n="ce.tl.t">{tx("ce.tl.t")}</h2></div><ol class="tl">{tls}</ol></div></section>
<section class="sec"><div class="wrap split"><div><h2 data-i18n="pgs.t">{tx("pgs.t")}</h2>{t("pgs.p","p","lead")}</div>{logo("logo--lg")}</div></section>
{cta_band()}
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-hidden="true"><button class="lb__x" type="button" aria-label="{tx("lb.close")}" data-i18n-attr="aria-label:lb.close">×</button><button class="lb__p" type="button" aria-label="{tx("lb.prev")}" data-i18n-attr="aria-label:lb.prev">‹</button><figure class="lb__f"><img alt="" id="lb-img"><figcaption id="lb-cap"></figcaption></figure><button class="lb__n" type="button" aria-label="{tx("lb.next")}" data-i18n-attr="aria-label:lb.next">›</button></div>'''
    return page("certificates.html","ce.title","ce.desc",body)

def contact():
    opts="".join(f'<option value="{s}" data-i18n="{nk}">{tx(nk)}</option>' for s,nk,dk,im,th in PRODUCTS)
    def fld(id_,lab,typ="text",req=True,ac=""):
        r=' required aria-required="true"' if req else ""
        return f'<div class="fld"><label for="{id_}" data-i18n="{lab}">{tx(lab)}</label><input id="{id_}" name="{id_}" type="{typ}"{r} {ac}><small class="err" id="{id_}-e" role="alert"></small></div>'
    body=f'''{page_hero("ct.hero.t","ct.hero.p")}
<section class="sec"><div class="wrap cform">
<div class="cinfo">{t("ct.intro","p","lead")}
<ul class="cards"><li><span data-i18n="ct.c.owner">{tx("ct.c.owner")}</span><strong>Jagannath Singh</strong></li><li><span data-i18n="ct.c.email">{tx("ct.c.email")}</span><strong class="ph-note" id="c-email" data-i18n="ct.ph">{tx("ct.ph")}</strong></li><li><span data-i18n="ct.c.phone">{tx("ct.c.phone")}</span><strong class="ph-note" id="c-phone" data-i18n="ct.ph">{tx("ct.ph")}</strong></li><li><span data-i18n="ct.c.addr">{tx("ct.c.addr")}</span><strong class="ph-note" id="c-addr" data-i18n="ct.ph">{tx("ct.ph")}</strong></li></ul>
<div class="mapph" id="map">{t("ct.map","p")}</div></div>
<form id="enq" class="form" novalidate method="post" action="#">
{fld("name","f.name",ac='autocomplete="name"')}{fld("email","f.email","email",ac='autocomplete="email"')}{fld("phone","f.phone","tel",ac='autocomplete="tel" inputmode="tel"')}{fld("subject","f.subject")}
<div class="fld"><label for="product" data-i18n="f.product">{tx("f.product")}</label><select id="product" name="product"><option value="" data-i18n="f.general">{tx("f.general")}</option>{opts}</select></div>
<div class="fld fld--msg"><label for="message" data-i18n="f.msg">{tx("f.msg")}</label><textarea id="message" name="message" rows="5" required aria-required="true"></textarea><small class="err" id="message-e" role="alert"></small></div>
<input type="text" name="_honey" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<button class="btn btn--gold" type="submit" id="send"><span data-i18n="f.send">{tx("f.send")}</span>{arrow()}</button>
<p class="status" id="status" role="status" aria-live="polite"></p></form></div></section>{cta_band()}'''
    return page("contact.html","ct.title","ct.desc",body,scripts='<script src="js/contact.js" defer></script>')

def journey():
    def ch(n,img,cls,ph=False):
        media = (f'<div class="ch__img reveal-img" style="aspect-ratio:{IMG[img][0]}/{IMG[img][1]}">{pic(img,None,sizes="(min-width:900px) 40vw,90vw")}</div>' if img
                 else f'<div class="ch__img ch__ph" role="img" aria-label="{tx("j.ph")}" data-i18n-attr="aria-label:j.ph"><span data-i18n="j.ph">{tx("j.ph")}</span></div>')
        return f'''<section class="ch ch--{cls}" id="ch{n}"><div class="wrap ch__in"><div class="ch__txt"><span class="ch__n">0{n}</span><h2 data-split data-i18n="j.{n}.t">{tx(f"j.{n}.t")}</h2>{t(f"j.{n}.p","p","lead")}</div>{media}</div></section>'''
    prods="".join(f'<a class="fin" href="product-{s}.html" style="aspect-ratio:{IMG[im][0]}/{IMG[im][1]}">{pic(im,nk,sizes="(min-width:900px) 18vw,40vw")}</a>' for s,nk,dk,im,th in PRODUCTS)
    body=f'''<section class="jh on-dark"><svg class="jh__path" viewBox="0 0 100 600" preserveAspectRatio="none" aria-hidden="true"><path id="jpath" d="M50 0C50 80 20 120 50 200S80 320 50 400 20 520 50 600" fill="none" stroke="#C5A15B" stroke-width=".4"/></svg><div class="wrap jh__in"><span class="eyebrow" data-i18n="h.story.eyebrow">{tx("h.story.eyebrow")}</span><h1 data-split data-i18n="j.hero.t">{tx("j.hero.t")}</h1>{t("j.hero.p","p","lead")}<a class="scrollcue" href="#ch1"><span data-i18n="scroll">{tx("scroll")}</span><i></i></a></div></section>
{ch(1,None,"a")}{ch(2,"products/sugar-cane","b")}{ch(3,"gallery/gallery-2","c")}{ch(4,"products/organic-jaggery","d")}{ch(5,"products/jaggery-powder","e")}
<section class="ch ch--f on-dark" id="ch6"><div class="wrap"><span class="ch__n">06</span><h2 data-split data-i18n="j.6.t">{tx("j.6.t")}</h2>{t("j.6.p","p","lead")}<div class="fins">{prods}</div><p style="margin-top:2rem"><a class="btn btn--gold" href="contact.html"><span data-i18n="cta.enquire">{tx("cta.enquire")}</span>{arrow()}</a></p></div></section>'''
    return page("journey.html","j.title","j.desc",body,body_class="journey")


GPOS={"gallery/gallery-1":"center 62%","gallery/gallery-2":"center 60%","gallery/gallery-3":"center 35%","gallery/gallery-4":"center 35%",
      "gallery/gallery-5":"center 50%","gallery/gallery-6":"center 22%","gallery/gallery-7":"center 50%","gallery/gallery-8":"center 60%",
      "products/desi-ghee":"center 45%","products/granular-jaggery":"center 55%","products/organic-jaggery":"center 55%","products/jaggery-powder":"center 55%","products/sugar-cane":"center"}
FIT={"products/desi-ghee":"contain","products/granular-jaggery":"cover","products/organic-jaggery":"cover","products/jaggery-powder":"contain","products/sugar-cane":"contain"}
ICONS={1:'<path d="M12 3l2.5 2.2 3.3-.3.9 3.2 2.8 1.8-1.4 3 1.4 3-2.8 1.8-.9 3.2-3.3-.3L12 21l-2.5-2.2-3.3.3-.9-3.2L2.5 14l1.4-3-1.4-3 2.8-1.8.9-3.2 3.3.3z"/><path d="M8.500 12l2.500 2.500 4.500-5"/>',
       2:'<path d="M12 3s6 6.400 6 11a6 6 0 0 1-12 0c0-4.600 6-11 6-11z"/>',
       3:'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11.500V16c0 1.500 3 3 6 3s6-1.500 6-3v-4.500"/>',
       4:'<path d="M5 21V4"/><path d="M5 4h12l-2 4 2 4H5"/>'}

def slider(sid, label_k, items, auto=4200, cls=""):
    ctl=(f'<div class="slider__ctl" data-for="{sid}"><button type="button" class="sbtn" data-act="prev" aria-label="{tx("sl.prev")}" data-i18n-attr="aria-label:sl.prev">\u2039</button>'
         f'<button type="button" class="sbtn sbtn--pp" data-act="toggle" aria-label="{tx("sl.pause")}" data-i18n-attr="aria-label:sl.pause" data-lab-pause="sl.pause" data-lab-play="sl.play"><span class="i-pause" aria-hidden="true"></span></button>'
         f'<button type="button" class="sbtn" data-act="next" aria-label="{tx("sl.next")}" data-i18n-attr="aria-label:sl.next">\u203a</button></div>')
    body=(f'<div class="slider {cls}" id="{sid}" data-slider data-autoplay="{auto}" role="region" aria-roledescription="carousel" aria-label="{tx(label_k)}" data-i18n-attr="aria-label:{label_k}">'
          f'<div class="slider__viewport"><div class="slider__track">{items}</div></div></div>')
    return ctl, body

def achievements():
    stats=[(5,"ac.s1"),(2,"ac.s2"),(3,"ac.s3"),(5,"ac.s4")]
    st="".join(f'<div class="stat" data-reveal><b data-count="{n}">{n}</b><span data-i18n="{k}">{tx(k)}</span></div>' for n,k in stats)
    ms="".join(f'<li data-reveal><span class="ms__d" data-i18n="ce.{n}.d">{tx(f"ce.{n}.d")}</span><strong data-i18n="ce.{n}.n">{tx(f"ce.{n}.n")}</strong><span class="ms__i" data-i18n="ce.{n}.i">{tx(f"ce.{n}.i")}</span></li>' for n in (1,6,2,3,4))
    return f'''<section class="ach on-beige sec"><div class="wrap"><div class="ach__head"><div><span class="eyebrow" data-i18n="h.ach.eyebrow">{tx("h.ach.eyebrow")}</span><h2 data-split data-i18n="h.ach.title">{tx("h.ach.title")}</h2></div>{t("h.ach.lead","p","lead")}</div>
<div class="stats">{st}</div><h3 class="ms__t" data-i18n="ac.m">{tx("ac.m")}</h3><ul class="ms">{ms}</ul></div></section>'''

def home():
    # ---- products slider (cards are 350px tall on desktop)
    cards="".join(f'''<article class="pcard slider__item" style="--fill:{edge_color('assets/images/'+img+'.jpg')};--fit:{FIT[img]};--pos:{GPOS[img]}">
<a class="pcard__img" href="product-{s}.html" tabindex="-1" aria-hidden="true">{pic(img,None,sizes="(min-width:1100px) 22vw,(min-width:560px) 45vw,86vw")}</a>
<div class="pcard__txt"><h3 data-i18n="{nk}">{tx(nk)}</h3>{t(dk,"p")}<a class="link-u" href="product-{s}.html"><span data-i18n="cta.explore">{tx("cta.explore")}</span>{arrow()}</a></div></article>''' for s,nk,dk,img,th in PRODUCTS)
    pc,pb=slider("sl-products","nav.products",cards,4200,"slider--products")
    phil="".join(f'<li data-reveal><span class="phil__n">0{i}</span><div><h3 data-i18n="h.phil.{i}t">{tx(f"h.phil.{i}t")}</h3>{t(f"h.phil.{i}d","p")}</div></li>' for i in range(1,5))
    why="".join(f'<li data-reveal><span class="why__ic" aria-hidden="true"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[i]}</svg></span><div><h3 data-i18n="h.why.{i}t">{tx(f"h.why.{i}t")}</h3>{t(f"h.why.{i}d","p")}</div></li>' for i in range(1,5))
    cert_items="".join(f'''<figure class="cert slider__item"><button type="button" class="cert__btn" {lb(b,f"ce.{n}.n","data-lb-group=certs")} aria-label="{tx("cta.view")}" data-i18n-attr="aria-label:cta.view">{pic(b,f"ce.{n}.n",sizes="(min-width:1100px) 30vw,(min-width:560px) 45vw,90vw")}</button>
<figcaption><strong data-i18n="ce.{n}.n">{tx(f"ce.{n}.n")}</strong><span data-i18n="ce.{n}.i">{tx(f"ce.{n}.i")}</span></figcaption></figure>''' for n,b in CERTS)
    cc,cb=slider("sl-certs","nav.certs",cert_items,4800,"slider--certs")
    gl=[("gallery/gallery-4","c.g4"),("gallery/gallery-1","c.g1"),("gallery/gallery-3","c.g3"),("gallery/gallery-2","c.g2"),("gallery/gallery-6","c.g6"),("gallery/gallery-8","c.g8"),("gallery/gallery-5","c.g5"),("gallery/gallery-7","c.g7")]
    gal_items="".join(f'<button type="button" class="gp slider__item" style="--pos:{GPOS[b]}" {lb(b,c,"data-lb-group=home")}>{pic(b,c,sizes="(min-width:1100px) 30vw,(min-width:560px) 45vw,90vw")}</button>' for b,c in gl)
    gc,gb=slider("sl-gallery","nav.gallery",gal_items,3800,"slider--gallery")
    hero_pic=(f'<picture class="hero__pic"><source type="image/webp" srcset="assets/images/hero/home-hero-760.webp 760w, assets/images/hero/home-hero.webp 1400w" sizes="(min-width:900px) 48vw, 92vw">'
              f'<img src="assets/images/hero/home-hero.png" width="1400" height="933" {at("alt","hero.alt")} fetchpriority="high" loading="eager" decoding="async"></picture>')
    body=f'''
<section class="hero on-dark" id="hero">
<svg class="hero__lines" viewBox="0 0 1200 800" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path class="draw" d="M-20 760C200 520 300 420 560 360S1000 240 1220 40" fill="none" stroke="#C5A15B" stroke-width="1.2" opacity=".5"/><path class="draw" d="M-20 800C260 640 420 560 700 520S1060 420 1220 300" fill="none" stroke="#A8B99A" stroke-width="1" opacity=".35"/></svg>
<div class="wrap hero__grid">
<div class="hero__txt"><span class="eyebrow" data-i18n="h.hero.eyebrow">{tx("h.hero.eyebrow")}</span>
<h1 class="hero__h"><span class="hl" data-split data-i18n="h.hero.l1">{tx("h.hero.l1")}</span><span class="hl hl--gold" data-split data-i18n="h.hero.l2">{tx("h.hero.l2")}</span></h1>
{t("h.hero.sub","p","lead hero__sub")}
<div class="hero__cta"><a class="btn btn--gold" href="products.html"><span data-i18n="cta.products">{tx("cta.products")}</span>{arrow()}</a><a class="btn btn--ghost" href="about.html"><span data-i18n="cta.story">{tx("cta.story")}</span></a></div></div>
<div class="hero__media"><span class="hero__ring" aria-hidden="true"></span>{hero_pic}</div></div>
<a class="scrollcue" href="#intro"><span data-i18n="scroll">{tx("scroll")}</span><i></i></a></section>

<div class="marq" aria-hidden="true"><div class="marq__t">{"".join(f'<span data-i18n="{k}">{tx(k)}</span><b>\u2726</b>' for k in ("h.marq1","h.marq2","h.marq3","h.marq4")*2)}</div></div>

<section class="intro sec" id="intro"><div class="wrap intro__grid">
<div class="intro__imgs"><div class="reveal-img i1" data-parallax>{pic("gallery/gallery-4","c.g4",sizes="(min-width:900px) 40vw,90vw",style="object-position:center 35%")}</div><div class="reveal-img i2" data-parallax="-1">{pic("products/sugar-cane","p.cane",sizes="(min-width:900px) 20vw,40vw")}</div></div>
<div><span class="eyebrow" data-i18n="h.intro.eyebrow">{tx("h.intro.eyebrow")}</span><h2 data-split data-i18n="h.intro.title">{tx("h.intro.title")}</h2>{t("h.intro.p1","p","lead")}{t("h.intro.p2","p")}<a class="link-u" href="about.html"><span data-i18n="cta.story">{tx("cta.story")}</span>{arrow()}</a></div></div></section>

<section class="prods on-beige sec" id="products"><div class="wrap"><div class="sec-head"><div><span class="eyebrow" data-i18n="h.prod.eyebrow">{tx("h.prod.eyebrow")}</span><h2 data-split data-i18n="h.prod.title">{tx("h.prod.title")}</h2>{t("h.prod.note","p","lead")}</div>{pc}</div>{pb}
<p class="sec-foot"><a class="btn btn--ghost" href="products.html"><span data-i18n="cta.viewall">{tx("cta.viewall")}</span>{arrow()}</a></p></div></section>

<section class="phil on-dark sec" id="philosophy"><div class="wrap phil__grid">
<div class="phil__media reveal-img">{pic("products/jaggery-powder","p.powder",sizes="(min-width:900px) 40vw,90vw")}</div>
<div class="phil__body"><span class="eyebrow" data-i18n="h.phil.eyebrow">{tx("h.phil.eyebrow")}</span><h2 data-split data-i18n="h.phil.title">{tx("h.phil.title")}</h2>{t("h.phil.lead","p","lead")}<ol class="phil__list">{phil}</ol></div></div></section>

<section class="why sec"><div class="wrap why__grid">
<div class="why__body"><span class="eyebrow" data-i18n="h.why.eyebrow">{tx("h.why.eyebrow")}</span><h2 data-split data-i18n="h.why.title">{tx("h.why.title")}</h2>{t("h.why.lead","p","lead")}<ul class="why__list">{why}</ul></div>
<div class="why__media"><div class="reveal-img why__img">{pic("products/organic-jaggery",None,sizes="(min-width:900px) 46vw,92vw")}</div><div class="why__badge">{logo("logo--sm")}<span data-i18n="pgs.t">{tx("pgs.t")}</span></div></div></div></section>

{achievements()}

<section class="certs sec"><div class="wrap"><div class="sec-head"><div><span class="eyebrow" data-i18n="h.cert.eyebrow">{tx("h.cert.eyebrow")}</span><h2 data-split data-i18n="h.cert.title">{tx("h.cert.title")}</h2>{t("h.cert.note","p","lead")}</div>{cc}</div>{cb}
<p class="sec-foot"><a class="btn btn--ghost" href="certificates.html"><span data-i18n="cta.certs">{tx("cta.certs")}</span>{arrow()}</a></p></div></section>

<section class="galp on-dark sec"><div class="wrap"><div class="sec-head"><div><span class="eyebrow" data-i18n="h.gal.eyebrow">{tx("h.gal.eyebrow")}</span><h2 data-split data-i18n="h.gal.title">{tx("h.gal.title")}</h2></div>{gc}</div>{gb}
<p class="sec-foot"><a class="btn btn--gold" href="gallery.html"><span data-i18n="cta.gallery">{tx("cta.gallery")}</span>{arrow()}</a></p></div></section>

<section class="storyb sec"><div class="storyb__bg" data-parallax="1.4">{pic("products/organic-jaggery",None,sizes="100vw")}</div><div class="wrap storyb__in"><span class="eyebrow" data-i18n="h.story.eyebrow">{tx("h.story.eyebrow")}</span><h2 data-split data-i18n="h.story.title">{tx("h.story.title")}</h2>{t("h.story.p","p","lead")}<a class="btn btn--gold" href="journey.html"><span data-i18n="h.story.cta">{tx("h.story.cta")}</span>{arrow()}</a></div></section>
{cta_band()}'''
    return page("index.html","h.title","h.desc",body,body_class="home",scripts='<script src="js/sliders.js" defer></script>')

def gallery():
    groups=[("products",[(b,k) for c,b,k in GAL if c=="products"],"1/1","cover"),
            ("training",[(b,k) for c,b,k in GAL if c=="training"],"16/10","cover"),
            ("events",[(b,k) for c,b,k in GAL if c=="events"],"4/3","cover"),
            ("certs",[(b,k) for c,b,k in GAL if c=="certs"],"4/3","contain")]
    chips="".join(f'<button type="button" class="chip{" is-on" if k=="all" else ""}" data-filter="{k}" aria-pressed="{"true" if k=="all" else "false"}" data-i18n="gl.f.{k}">{tx(f"gl.f.{k}")}</button>' for k in ("all","products","events","training","certs"))
    sec=""
    for cat,its,ar,fit in groups:
        cells="".join(f'<figure class="gi" data-reveal><button type="button" class="gi__btn" style="--pos:{GPOS.get(b,"center")}" {lb(b,k,"data-lb-group=gal")}>{pic(b,k,sizes="(min-width:1100px) 30vw,(min-width:560px) 45vw,92vw")}</button><figcaption data-i18n="{k}">{tx(k)}</figcaption></figure>' for b,k in its)
        sec+=f'<section class="ggroup ggroup--{cat}" data-cat="{cat}" style="--ar:{ar};--fit:{fit}"><h2 class="ggroup__t"><span data-i18n="gl.g.{cat}">{tx(f"gl.g.{cat}")}</span><small>{len(its):02d}</small></h2><div class="ggrid">{cells}</div></section>'
    body=f'''{page_hero("gl.hero.t","gl.hero.p")}<section class="sec gal"><div class="wrap"><div class="chips" role="group" aria-label="Filter">{chips}</div>{sec}{t("gl.note","p","small")}</div></section>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-hidden="true"><button class="lb__x" type="button" aria-label="{tx("lb.close")}" data-i18n-attr="aria-label:lb.close">\u00d7</button><button class="lb__p" type="button" aria-label="{tx("lb.prev")}" data-i18n-attr="aria-label:lb.prev">\u2039</button><figure class="lb__f"><img alt="" id="lb-img"><figcaption id="lb-cap"></figcaption></figure><button class="lb__n" type="button" aria-label="{tx("lb.next")}" data-i18n-attr="aria-label:lb.next">\u203a</button></div>'''
    return page("gallery.html","gl.title","gl.desc",body)
