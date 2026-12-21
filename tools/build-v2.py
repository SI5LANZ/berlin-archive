"""Build v2/index.html (red monochrome "Banshees" look) from index.html.
Same app logic and same Firebase data, only the styling and image set differ.
Run: python3 tools/build-v2.py
"""
import os, re

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(root, "index.html"), encoding="utf-8").read()
bw = set(os.listdir(os.path.join(root, "img", "bw")))

def img(m):
    name = m.group(1)
    return f'../img/bw/{name}' if name in bw else f'../img/{name}'

s = re.sub(r"img/([\w.-]+\.(?:jpg|png))", img, s)
s = s.replace("import('./firebase-config.js')", "import('../firebase-config.js')")
s = s.replace("<title>Berlin Archive</title>", "<title>Berlin Archive (red)</title>")

OVERRIDE = """
/* ===== Version 2: red monochrome ===== */
:root{--bg:light-dark(#DDD9D1,#1B1918);--ink:light-dark(#E8341F,#FF5A43);--muted:light-dark(#E8341F,#FF5A43);
  --blue:light-dark(#E8341F,#FF5A43);--cobalt:#E8341F;--red:#E8341F;--dark:#1B1918;
  --solid:light-dark(#1B1918,#EDE9E1);--onsolid:light-dark(#EDE9E1,#1B1918);--rule:light-dark(#E8341F,#FF5A43);--hair:light-dark(rgba(232,52,31,.45),rgba(255,90,67,.45));--field:light-dark(rgba(232,52,31,.07),rgba(255,90,67,.08))}
body{font-size:14.5px}
.mut,.sub,.where,.note,.n,.cap span,.hero p,.steps,label.lab,.free,.row .t,.row .c,.row .s{color:var(--ink)!important;opacity:.85}
h1,h2,h3{letter-spacing:-.04em}
h1 em,h2 em,h3 em{opacity:1!important}
.mark i,.mark i:nth-child(2),.mark i:nth-child(3){background:var(--red)}
.mark i:nth-child(2){background:none;border:1.5px solid var(--red)}
.tabs a{color:var(--ink);opacity:.6;text-transform:uppercase;font-size:11.5px;font-weight:500;letter-spacing:.02em}
.tabs a[aria-current=page]{opacity:1}
.me button{border-color:var(--hair);color:var(--ink)}
.me button[aria-pressed=true]{background:var(--red);color:var(--bg)}
#imp-top{background:var(--solid);border-color:var(--solid);color:var(--onsolid)}
.gate .sun{display:block;background:var(--red)}
.gate img{filter:grayscale(1) contrast(1.1)}
.hero h1{font-size:clamp(56px,11vw,150px)}
.hero .dates{color:var(--ink)}
/* Collage: red circles and rectangles over B/W photos */
.plates .big::after{display:block;background:var(--red);mix-blend-mode:screen;left:auto;right:12%;top:14%;width:30%;height:46%}
.plates .big::before{content:"";position:absolute;z-index:1;width:22%;aspect-ratio:1;border-radius:50%;background:var(--red);left:8%;bottom:10%;mix-blend-mode:screen}
.plates .small{position:relative}
.plates .small::after{content:"";position:absolute;width:34%;aspect-ratio:1;border-radius:50%;background:var(--red);right:-6%;top:-12%}
.tile .im{position:relative}
.tile .im::after{content:"";position:absolute;pointer-events:none;background:var(--red)}
.tile:nth-child(3n+1) .im::after{left:12%;top:14%;width:38%;height:30%}
.tile:nth-child(3n+2) .im::after{width:46%;aspect-ratio:1;border-radius:50%;right:-8%;bottom:-8%}
.tile:nth-child(3n) .im::after{width:30%;height:58%;left:0;bottom:0}
.empty>img{box-shadow:none}
.empty{position:relative}
.closing{position:relative}
.closing::after{content:"";position:absolute;width:clamp(90px,14vw,190px);aspect-ratio:1;border-radius:50%;background:var(--solid);left:calc(58.33% - clamp(45px,7vw,95px));top:12%}
@media(max-width:860px){.closing::after{left:auto;right:8%;top:auto;bottom:calc(100% - 300px)}}
.overview{background:var(--red);color:var(--dark)}
.overview h2{color:var(--dark)}
.overview .imp{background:var(--dark);border-color:var(--dark);color:#DDD9D1}
.btn{background:var(--red);border-color:var(--red);color:#fff}
.btn.red{background:var(--solid);border-color:var(--solid);color:var(--onsolid)}
.link{color:var(--ink)}
textarea{border-bottom-color:var(--red)}
.pill{border-color:var(--hair);color:var(--ink)}
.pill[aria-pressed=true]{background:var(--red);border-color:var(--red);color:#fff}
.item .nm,.entry h4,.row button{font-family:var(--sans);font-weight:600;letter-spacing:-.035em;color:var(--ink)}
.item .nm{font-size:24px}.entry h4{font-size:22px}.row button{font-size:17px;text-transform:uppercase;letter-spacing:-.01em}
.ib{color:var(--ink)}
.ib[aria-pressed=true],.ib.ok[aria-pressed=true]{color:var(--solid)}
.tile .cap b,.tile[aria-pressed=true] .cap b{color:var(--ink)}
.tile .im{background:var(--dark)}
.tile[aria-pressed=true] .im{outline-color:var(--solid)}
.tile .cap{text-transform:uppercase;font-size:11px;letter-spacing:.02em}
.entry .on{color:var(--solid)}
/* Program as a red ruled table */
.days{border-top:1.5px solid var(--rule)}
.day{border-bottom:1px solid var(--rule)}
.day .d{color:var(--ink)}
.row{border-bottom:1px solid var(--hair)}
.day.nye{background:var(--red);color:var(--dark)}
.day.nye .d,.day.nye .note,.day.nye .w,.day.nye .row .t,.day.nye .row .c,.day.nye .free,.day.nye .row button{color:var(--dark)!important}
.day.nye .row{border-color:rgba(27,25,24,.35)}
.closing p{background:var(--red);color:var(--dark)}
.sheet form{border-top-color:var(--red)}
.toast{background:var(--solid);color:var(--onsolid)}
.signin-in{position:relative;isolation:isolate}
.signin-in img{filter:grayscale(1);position:relative}
.signin-in::before{content:"";position:absolute;z-index:-1;width:150px;aspect-ratio:1;border-radius:50%;background:var(--red);left:150px;top:-26px}
"""
s = s.replace("</style>", OVERRIDE + "</style>", 1)
os.makedirs(os.path.join(root, "v2"), exist_ok=True)
open(os.path.join(root, "v2", "index.html"), "w", encoding="utf-8").write(s)
print("built v2/index.html")
