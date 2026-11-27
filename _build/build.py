import os, json, sys
sys.path.insert(0, os.path.dirname(__file__))
from strings import S
import pages
OUT=os.path.join(os.path.dirname(__file__),"..")
def w(name, txt):
    with open(os.path.join(OUT,name),"w",encoding="utf-8") as f: f.write(txt)
w("index.html",pages.home()); w("about.html",pages.about()); w("products.html",pages.products())
for s in pages.PD: w(f"product-{s}.html",pages.product(s))
w("gallery.html",pages.gallery()); w("certificates.html",pages.certificates()); w("contact.html",pages.contact()); w("journey.html",pages.journey())
tr={l:{k:v[l] for k,v in S.items()} for l in ("en","hi")}
w("js/translations.js","/* Generated from _build/strings.py. Edit strings there, or edit this file directly. */\nwindow.GJU_I18N="+json.dumps(tr,ensure_ascii=False,indent=1)+";\n")
print("built",len([f for f in os.listdir(OUT) if f.endswith('.html')]),"pages")
