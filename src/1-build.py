# -*- coding: utf-8 -*-
import json, html, os, urllib.parse

WA = "201554928877"

def wa(name, colour, price=None, cat=None, sizes=None):
    unit = "درجة" if cat == "makeup" else "لون"
    msg = "أهلاً لوليتا ستور، عايز أطلب: %s — %s %s." % (name, unit, colour)
    if price:
        msg += " السعر: %d جنيه." % price
    if sizes:
        msg += " المقاسات المتاحة: %s." % " / ".join(sizes)
    msg += "" if cat == "makeup" else " المقاس:"
    return "https://wa.me/%s?text=%s" % (WA, urllib.parse.quote(msg))

# name, cat, [(colour label, hex, image file or None)]
# makeup products go here too: cat="makeup", shades as the "colours" list, e.g.
#   dict(name="أحمر شفاه مطفي", cat="makeup", colours=[("أحمر", "#B3122B", "image-....jpg")]),
# a makeup card shows "درجة/درجات", its WhatsApp text says "درجة X" and carries no "المقاس:".
# The مكياج chip stays hidden until P holds at least one cat="makeup" product.
P = [
 dict(name="طقم أطفال بنات Snoopy — كود 2027", cat="kids", sub="girls",
      sizes=["4", "6", "8", "10"],
      colours=[("أسود / أزرق سماوي", "#1A1A1A", "image-a93fe462.jpg"),
               ("بمبي / أزرق سماوي", "#E8478C", "image-099a9a50.jpg")]),
 dict(name="طقم أطفال بنات Pablo miu miu — كود 2041", cat="kids", sub="girls",
      sizes=["6", "8", "10", "12"],
      colours=[("رمادي بخط أسود", "#B8B8B8", "image-290bf5ea.jpg"),
               ("نبيتي بخط أبيض", "#6E1420", "image-b11fc22e.jpg")]),
 dict(name="طقم أطفال ولاد جاكيت بومبر وجينز — كود 2136", cat="kids", sub="boys",
      sizes=["6", "8", "10", "12"],
      colours=[("كاروهات أزرق / جينز أسود", "#2B3A55", "image-b6074e78.jpg")]),
 dict(name="طقم أطفال بنات هودي وجينز — كود 546", cat="kids", sub="girls",
      sizes=["12", "14", "16", "18"],
      colours=[("نبيتي / جينز أزرق", "#6B1B3A", "image-bc5b5fb5.jpg"),
               ("موف / جينز أزرق", "#8B5FB0", "image-32fc443b.jpg"),
               ("بمبي / جينز رمادي", "#F0A0B8", "image-e91e74d6.jpg")]),
 dict(name="طقم رياضي أطفال ولاد — كود 4080", cat="kids", sub="boys",
      sizes=["12", "14", "16", "18"],
      colours=[("أبيض / أسود", "#E8E8E8", "image-0a5645ff.jpg")]),
 dict(name="طقم رياضي أطفال ولاد — كود 4105", cat="kids", sub="boys",
      sizes=["12", "14", "16", "18"],
      colours=[("أبيض / أسود بخطوط", "#EDEDED", "image-ef4a74ca.jpg")]),
 dict(name="طقم رياضي أطفال ولاد — كود 4095", cat="kids", sub="boys",
      sizes=["12", "14", "16", "18"],
      colours=[("أسود / بيج", "#1A1A1A", "image-19e8fd69.jpg")]),
 dict(name="طقم بيبي قطعتين little one", cat="kids", sub="baby",
      sizes=["1", "2", "3", "4"],
      colours=[("بيج / أحمر", "#C0392B", "image-799f1fe8.jpg")]),
 dict(name="طقم رياضي أطفال NOAH KIDS — كود 001", cat="kids", sub="boys",
      sizes=["4", "6", "8", "10", "12", "14"],
      colours=[("نبيتي", "#7B1E2B", "image-51757026.jpg")]),
 dict(name="طقم رياضي أطفال ولاد بخطوط عاكسة — كود 800", cat="kids", sub="boys",
      sizes=["12", "14", "16", "18"],
      colours=[("أسود", "#141416", "image-6b321054.jpg")]),
 dict(name="طقم أطفال هودي وجينز — كود 804", cat="kids", sub="boys",
      sizes=["6", "8", "10", "12"],
      colours=[("أبيض / جينز رمادي", "#EDEDED", "image-2bfa6c81.jpg"),
               ("أسود / جينز أزرق", "#151515", "image-f14df2e1.jpg")]),
 dict(name="طقم مشجر بتطريز ورد", cat="sets", colours=[
   ("بني / فضي", "#6B4423", "image-e476a0b0.jpg"),
   ("بمبي / أسود", "#F29BC0", "image-c9650eb4.jpg"),
   ("أخضر / أسود", "#2E6B4F", "image-8cd7beed.jpg"),
   ("نبيتي / أسود", "#7B1E2B", "image-da6302b3.jpg"),
   ("أسود / فضي", "#16161A", "image-cbd165e0.jpg"),
 ]),
 dict(name="فستان كوردروي بـV وياقة قميص", cat="dresses", colours=[
   ("بني", "#6B4423", "image-c95b6eac.jpg"),
   ("روز", "#C07A8A", "image-04e26e63.jpg"),
   ("نبيتي", "#7B1E2B", "image-5d41315b.jpg"),
   ("أسود", "#16161A", None),
   ("موف", "#8E6A7E", None),
   ("كريمي", "#EFE6D2", None),
   ("كحلي", "#1B2A4A", None),
 ], lead="image-c44425b4.jpg"),
 dict(name="فستان مشجر بأزرار شمس", cat="dresses", colours=[
   ("بيج", "#D8C3A0", "image-5fed435b.jpg"),
   ("كريمي", "#EFE6D2", "image-51fd070b.jpg"),
   ("أسود", "#16161A", "image-aca74353.jpg"),
   ("نبيتي", "#7B1E2B", "image-02b6a4f9.jpg"),
 ]),
 dict(name="فستان كوردروي بياقة عالية", cat="dresses", colours=[
   ("أسود", "#141414", "image-584104ee.jpg"),
   ("أخضر غامق", "#25402E", "image-584104ee.jpg"),
   ("مستردة", "#B0812A", "image-584104ee.jpg"),
   ("كراميل", "#B98D5B", "image-584104ee.jpg"),
   ("أزرق باهت", "#8A9BB0", "image-584104ee.jpg"),
   ("نبيتي", "#5E1B2C", "image-584104ee.jpg"),
 ]),
 dict(name="كارديجان فاز بأزرار", cat="cardigans", colours=[
   ("كريمي", "#E3DAC6", "image-92062f4f.jpg"),
   ("أزرق رمادي", "#6C7F9B", "image-92062f4f.jpg"),
   ("بني", "#6B4B33", "image-92062f4f.jpg"),
   ("خردلي", "#A9761F", "image-92062f4f.jpg"),
   ("نبيتي", "#6E1F33", "image-92062f4f.jpg"),
   ("كحلي", "#1C2437", "image-92062f4f.jpg"),
 ]),
 dict(name="بالطو صوف", cat="cardigans", colours=[
   ("خردلي", "#B4813C", "image-11d2a8d0.jpg"),
 ]),
 dict(name="فستان مخمل بأكمام منفوشة", cat="dresses", colours=[
   ("نبيتي", "#7B1E2B", "image-811b9476.jpg"),
 ]),
 dict(name="فستان مخمل بياقة عالية", cat="dresses", colours=[
   ("أخضر", "#2E6B4F", "image-b9de0db8.jpg"),
 ]),
 dict(name="فستان مخمل بحلية عملات ذهبية", cat="dresses", colours=[
   ("أخضر فاتح", "#8FA57E", "image-624c9001.jpg"),
   ("أخضر غامق", "#3B4A2E", "image-cef5c7ee.jpg"),
 ]),
 dict(name="طقم رياضي بجاكيت جينز", cat="sets", colours=[
   ("رمادي", "#A9ADB3", "image-240e0a6c.jpg"),
 ]),
 dict(name="جاكيت تويد وجيبة", cat="dresses", colours=[
   ("أبيض وأسود", "#2B2B2B", "image-d16f4727.jpg"),
 ]),
 dict(name="فستان مخمل بهودي", cat="dresses", colours=[
   ("أخضر", "#2E6B4F", "image-f60e2d2a.jpg"),
 ]),
 dict(name="سويت شيرت أوفر سايز", cat="sweats", colours=[
   ("كريمي", "#EFE6D2", "image-8ba78e07.jpg"),
   ("أحمر", "#C0202A", "image-dab7e23b.jpg"),
 ]),
 dict(name="طقم رياضي هودي ببطانة كاروهات", cat="sets", colours=[
   ("بني", "#5A3A26", "image-7df6c0c0.jpg"),
 ]),
 dict(name="بالطو تيدي طويل", cat="cardigans", colours=[
   ("بمبي", "#F0C7CE", "image-483c8ad8.jpg"),
   ("بني", "#5B4232", "image-14b387fe.jpg"),
 ]),
 dict(name="طقم سويت شيرت أوفر سايز بأكمام ملونة", cat="sets", colours=[
   ("رمادي / بمبي", "#D6D3CF", "image-19d8a160.jpg"),
 ]),
 dict(name="فستان أسود بفيست جينز مفرنج", cat="dresses", colours=[
   ("أسود", "#141414", "image-8d4f075b.jpg"),
 ]),
 dict(name="طقم ملابس منزلية مخمل بغزال", cat="sets", colours=[
   ("كحلي", "#1B2A52", "image-813e616e.jpg"),
   ("أسود", "#141414", "image-eaffa12a.jpg"),
 ]),
 dict(name="طقم رياضي أسود بحواف نبيتي", cat="sets", colours=[
   ("أسود / نبيتي", "#241318", "image-5fc904a5.jpg"),
 ]),
]

PRICE = {"dresses": 950, "sets": 750}

# قسم الأطفال: كل قطعة أطفال بتاخد sub="boys" (ولاد) أو sub="girls" (بنات)،
# وبتظهر بنفس الكارت واللون والسعر وزرار واتساب زي باقي الأقسام.
KIDS_VISIBLE_WHEN_EMPTY = False   # False = القسم مخفي لحد ما تنزل أول قطعة أطفال
CATS = [("all","الكل"),("dresses","فساتين"),("sets","أطقم"),("cardigans","كارديجان وبالطو"),("jackets","جاكيتات"),("sweats","سويت شيرتات"),("kids","أطفال"),("makeup","مكياج")]
CATS = [c for c in CATS if c[0] in ("all", "makeup", "kids") or any(p["cat"]==c[0] for p in P)]
KIDS_COUNT = sum(1 for p in P if p["cat"]=="kids")
SHOW_KIDS = KIDS_COUNT > 0 or KIDS_VISIBLE_WHEN_EMPTY

MK_COUNT = sum(1 for p in P if p["cat"]=="makeup")

AR = "٠١٢٣٤٥٦٧٨٩"
def ar(n):
    return "".join(AR[int(c)] for c in str(n))

total_colours = sum(len(p["colours"]) for p in P)

def card_html(i, p):
    imgs = [c[2] for c in p["colours"] if c[2]]
    lead = p.get("lead") or imgs[0]
    # swatch order: colours with images first
    sw = ""
    lead_idx = 0
    for j,(l0,h0,i0) in enumerate(p["colours"]):
        if i0 and i0 == lead:
            lead_idx = j
            break
    for j,(label,hexv,img) in enumerate(p["colours"]):
        active = " is-on" if j == lead_idx else ""
        sw += ('<button class="sw%s" type="button" data-img="%s" data-colour="%s" '
               'style="--c:%s" title="%s" aria-label="%s"></button>') % (
               active, img or "", html.escape(label), hexv, html.escape(label), html.escape(label))
    n = len(p["colours"])
    mk = p["cat"] == "makeup"
    if mk:
        count = ("درجة واحدة" if n==1 else ("درجتين" if n==2 else str(n)+" درجات"))
        unit = "الدرجة"
    else:
        count = ("لون واحد" if n==1 else ("لونين" if n==2 else str(n)+" ألوان"))
        unit = "اللون"
    pr = PRICE.get(p["cat"])
    price_html = ('<span class="price"><b>%d</b> جنيه</span>' % pr) if pr else '<span class="price"><span class="tbd">السعر على واتساب</span></span>'
    first = p["colours"][0]
    return f'''
    <article class="card" data-cat="{p['cat']}" data-sub="{p.get('sub') or ''}" data-name="{html.escape(p['name'])}" data-price="{pr or ''}" data-sizes="{','.join(p.get('sizes') or [])}">
      <div class="ph">
        <img src="img/{lead}" alt="{html.escape(p['name'])}" loading="lazy">
        <span class="badge">{count}</span>
      </div>
      <div class="cb">
        <h3>{html.escape(p['name'])}</h3>
        {'<div class="sw-row">%s</div>' % sw if len(p['colours'])>1 else ''}
        {'<div class="sel">%s: <b>%s</b></div>' % (unit, html.escape(first[0])) if len(p['colours'])>1 else ''}
        {'<div class="szl">المقاسات: %s</div>' % " · ".join(p['sizes']) if p.get('sizes') else ''}
        <div class="cf">
          {price_html}
          <a class="order" href="{wa(p['name'], first[0], pr, p['cat'], p.get('sizes'))}" target="_blank" rel="noopener">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.6-6.1c-.3-.1-1.6-.8-1.8-.9s-.4-.1-.6.1-.7.9-.9 1.1-.4.2-.7.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.6-1.2.1-.2 0-.4 0-.5s-.6-1.5-.9-2-.5-.4-.6-.4h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.1 4.5c1.9.7 2.3.6 2.7.6a3 3 0 0 0 2-1.4 2.4 2.4 0 0 0 .2-1.4c-.1-.1-.3-.2-.6-.3Z"/></svg>
            اطلب على واتساب
          </a>
        </div>
      </div>
    </article>'''

cards = "".join(card_html(i,p) for i,p in enumerate(P))

chips = ""
for key,label in CATS:
    if key == "kids" and not SHOW_KIDS:
        continue
    n = len(P) if key=="all" else sum(1 for p in P if p["cat"]==key)
    tag = "جديد" if (key == "makeup" and n == 0) else ("قريب" if (key == "kids" and n == 0) else n)
    chips += f'<button class="chip{" is-on" if key=="all" else ""}" data-f="{key}" type="button">{label} <span>{tag}</span></button>'
chips += '<a class="chip go" href="#custom">\u270e \u0642\u0633\u0645 \u0627\u0644\u064a\u0648\u0632\u064a\u0631</a>'

CSS = """
:root{--navy:#0B1533;--navy2:#111E45;--ink:#050A18;--gold:#C9A227;--gold2:#E7C96A;--ivory:#F8F5EE;--paper:#FFFDF8;--muted:#8C93A6;--line:#E6E0D2}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--ivory);color:#14161C;font-family:"Cairo","Noto Kufi Arabic",system-ui,sans-serif;line-height:1.6}
img{display:block;max-width:100%}
a{text-decoration:none;color:inherit}
.wrap{max-width:1240px;margin:0 auto;padding:0 20px}
/* top strip */
.strip{background:var(--ink);color:#D9DCE4;font-size:12.5px;letter-spacing:.2px}
.strip .wrap{display:flex;gap:18px;align-items:center;justify-content:space-between;height:38px}
.strip b{color:var(--gold2);font-weight:600}
.strip .tel{direction:ltr;unicode-bidi:isolate;display:inline-block;font-family:"Cairo",sans-serif}
/* header */
header{background:linear-gradient(180deg,#0B1533 0%,#0A1230 100%);color:#fff;position:relative;overflow:hidden}
header:after{content:"";position:absolute;inset:0;background:
  radial-gradient(900px 300px at 80% -40%,rgba(201,162,39,.20),transparent 70%),
  radial-gradient(700px 320px at 10% 120%,rgba(201,162,39,.10),transparent 70%);pointer-events:none}
.hd{position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:16px 0}
.brand{display:flex;align-items:center;gap:12px}
.mark{width:46px;height:46px;border-radius:50%;border:1px solid rgba(231,201,106,.55);display:grid;place-items:center;color:var(--gold2);font-family:"El Messiri","Cairo",serif;font-size:24px;font-weight:700;background:rgba(231,201,106,.06)}
.bn{display:flex;flex-direction:column;line-height:1.25}
.bn b{font-family:"El Messiri","Cairo",serif;font-size:21px;font-weight:700;letter-spacing:.2px}
.bn span{font-size:11px;letter-spacing:3px;color:rgba(255,255,255,.55);text-transform:uppercase}
.hd .cta{display:inline-flex;align-items:center;gap:8px;border:1px solid rgba(231,201,106,.5);color:var(--gold2);padding:9px 16px;border-radius:999px;font-size:13.5px;font-weight:600}
.hd .cta svg{width:17px;height:17px;fill:currentColor}
/* hero */
.hero{position:relative;z-index:2;padding:18px 0 30px;display:grid;grid-template-columns:1.25fr .75fr;gap:30px;align-items:end}
.eyebrow{display:inline-flex;align-items:center;gap:8px;color:var(--gold2);font-size:12.5px;letter-spacing:2px;margin:0 0 10px}
.eyebrow:before{content:"";width:26px;height:1px;background:var(--gold)}
.hero h1{font-family:"El Messiri","Cairo",serif;font-size:52px;line-height:1.15;margin:0 0 12px;font-weight:700}
.hero h1 em{font-style:normal;color:var(--gold2)}
.hero p{margin:0;color:#C7CCD8;font-size:16px;max-width:46ch}
.stats{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}
.stat{border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:10px 14px;min-width:96px}
.stat b{display:block;font-family:"El Messiri",serif;font-size:22px;color:#fff}
.stat span{font-size:11.5px;color:rgba(255,255,255,.6)}
.hero .card-note{align-self:end;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);border-radius:16px;padding:16px 18px;color:#D5D9E2;font-size:13.5px}
.hero .card-note b{color:var(--gold2);display:block;font-family:"El Messiri",serif;font-size:17px;margin-bottom:4px}
/* chips */
.chips{position:sticky;top:0;z-index:20;background:rgba(248,245,238,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.chips .wrap{display:flex;gap:8px;overflow-x:auto;padding:12px 20px;scrollbar-width:none}
.chips .wrap::-webkit-scrollbar{display:none}
.chip{white-space:nowrap;border:1px solid #DDD6C6;background:#fff;color:#3A3F4B;border-radius:999px;padding:8px 14px;font-family:inherit;font-size:13.5px;font-weight:600;cursor:pointer;transition:.18s}
.chip span{color:#9AA0AE;font-weight:500;font-size:12px}
.chip:hover{border-color:#C9A227}
.chip.is-on{background:var(--navy);border-color:var(--navy);color:#fff}
.chip.is-on span{color:rgba(255,255,255,.6)}
.chip.go{background:linear-gradient(180deg,#E7C96A,#C9A227);border-color:#C9A227;color:#0B1533}
.chip.go:hover{border-color:#B08D1F;color:#0B1533}
/* grid */
.sec{padding:26px 0 8px}
.sec-h{display:flex;align-items:baseline;justify-content:space-between;gap:14px;margin-bottom:18px}
.sec-h h2{font-family:"El Messiri",serif;font-size:26px;margin:0;color:#0B1533}
.sec-h p{margin:0;color:var(--muted);font-size:13.5px}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.card{background:var(--paper);border:1px solid var(--line);border-radius:16px;overflow:hidden;display:flex;flex-direction:column;transition:transform .2s,box-shadow .2s,border-color .2s}
.card:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(11,21,51,.10);border-color:#D8CFB8}
.ph{position:relative;aspect-ratio:3/4;background:#EFEBE2;overflow:hidden}
.ph img{width:100%;height:100%;object-fit:cover;object-position:50% 22%;transition:transform .5s}
.card:hover .ph img{transform:scale(1.03)}
.badge{position:absolute;top:10px;inset-inline-start:10px;background:rgba(5,10,24,.72);color:#F3E7C4;font-size:11px;padding:4px 9px;border-radius:999px;backdrop-filter:blur(4px)}
.cb{padding:12px 13px 13px;display:flex;flex-direction:column;gap:9px;flex:1}
.cb h3{margin:0;font-size:14.5px;font-weight:700;color:#121727;line-height:1.45;min-height:2.9em}
.sw-row{display:flex;flex-wrap:wrap;gap:6px}
.sw{width:19px;height:19px;border-radius:50%;border:0;padding:0;cursor:pointer;background:var(--c);box-shadow:0 0 0 1px rgba(0,0,0,.14) inset;position:relative}
.sw.is-on{box-shadow:0 0 0 2px #fff,0 0 0 4px var(--gold)}
.cf{margin-top:auto;display:flex;align-items:center;justify-content:space-between;gap:8px;padding-top:4px;border-top:1px dashed #E7E0D0}
.price{font-size:12.5px;color:#8A6A16;font-weight:600}
.price b{font-family:"El Messiri",serif;font-size:17px;font-weight:700;color:#0B1533}
.order{display:inline-flex;align-items:center;gap:6px;background:linear-gradient(180deg,#12204A,#0B1533);color:#F5E9C6;font-size:12px;font-weight:700;padding:8px 11px;border-radius:10px;border:1px solid rgba(201,162,39,.35)}
.order svg{width:14px;height:14px;fill:#4FD07A}
.order:hover{background:#0A1230}
.empty{display:none;padding:40px;text-align:center;color:var(--muted)}
.sel{font-size:12.5px;color:#8C93A6;margin:0 0 4px;display:flex;gap:5px;align-items:center}
.sel b{color:#14161C;font-weight:800}
.cta-card{grid-column:auto;border-radius:16px;border:1px solid rgba(201,162,39,.35);background:
  radial-gradient(600px 240px at 90% -20%,rgba(201,162,39,.22),transparent 70%),linear-gradient(180deg,#0B1533,#0A1230);
  color:#fff;padding:26px;display:flex;flex-direction:column;justify-content:center;gap:12px;position:relative;overflow:hidden}
.cta-card:before{content:"";position:absolute;inset:12px;border:1px solid rgba(231,201,106,.16);border-radius:10px;pointer-events:none}
.cta-card h3{font-family:"El Messiri",serif;font-size:23px;margin:0;line-height:1.4}
.cta-card p{margin:0;color:#C3C9D6;font-size:13.5px;max-width:52ch}
.cta-card a{align-self:flex-start;margin-top:6px;background:linear-gradient(180deg,#E7C96A,#C9A227);color:#0B1533;padding:11px 18px;border-radius:11px;font-weight:800;font-size:13.5px;display:inline-flex;align-items:center;gap:8px}
.cta-card a svg{width:15px;height:15px;fill:#0B1533}
/* custom request section */
.custom{margin-top:34px;scroll-margin-top:76px}
.custom .in{background:linear-gradient(180deg,#0B1533,#0A1230);border-radius:20px;padding:30px;color:#fff;display:grid;grid-template-columns:.85fr 1.15fr;gap:28px;position:relative;overflow:hidden;border:1px solid rgba(201,162,39,.28)}
.custom .in:before{content:"";position:absolute;inset:0;background:radial-gradient(600px 260px at 15% -20%,rgba(201,162,39,.18),transparent 70%);pointer-events:none}
.custom .copy,.custom form{position:relative;z-index:2}
.custom .eyebrow2{display:inline-flex;align-items:center;gap:8px;color:var(--gold2);font-size:12px;letter-spacing:2px;margin:0 0 10px}
.custom h2{font-family:"El Messiri",serif;font-size:27px;margin:0 0 10px;line-height:1.4}
.custom .copy p{margin:0 0 14px;color:#C3C9D6;font-size:14px}
.custom ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:8px}
.custom li{display:flex;gap:8px;align-items:flex-start;font-size:13px;color:#D5D9E2}
.custom li:before{content:"◆";color:var(--gold2);font-size:10px;margin-top:5px}
.cform{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.13);border-radius:16px;padding:18px;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.fld{display:flex;flex-direction:column;gap:6px}
.fld.full{grid-column:1/-1}
.fld label{font-size:12.5px;color:#C7CCD8}
.fld label i{font-style:normal;color:#8C93A6;font-size:11px}
.fld input,.fld textarea{font-family:inherit;font-size:13.5px;color:#fff;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.16);border-radius:11px;padding:10px 12px;outline:none;transition:.18s}
.fld textarea{min-height:92px;resize:vertical;line-height:1.75}
.fld input::placeholder,.fld textarea::placeholder{color:rgba(255,255,255,.34)}
.fld input:focus,.fld textarea:focus{border-color:var(--gold);background:rgba(255,255,255,.10);box-shadow:0 0 0 3px rgba(201,162,39,.14)}
.pick{display:flex;flex-wrap:wrap;gap:7px}
.pk{font-family:inherit;font-size:12.5px;font-weight:600;color:#E4E7EE;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:7px 13px;cursor:pointer;transition:.15s}
.pk:hover{border-color:rgba(231,201,106,.6)}
.pk.is-on{background:linear-gradient(180deg,#E7C96A,#C9A227);border-color:#C9A227;color:#0B1533}
.cf-btn{grid-column:1/-1;display:inline-flex;align-items:center;justify-content:center;gap:9px;background:linear-gradient(180deg,#E7C96A,#C9A227);color:#0B1533;font-weight:800;font-size:14.5px;padding:13px 18px;border-radius:12px;border:0;cursor:pointer}
.cf-btn svg{width:17px;height:17px;fill:#0B1533}
.cf-btn:hover{filter:brightness(1.05)}
.cf-prev{grid-column:1/-1;background:rgba(5,10,24,.45);border:1px dashed rgba(255,255,255,.16);border-radius:12px;padding:11px 13px}
.cf-prev b{display:block;font-size:11px;letter-spacing:1px;color:var(--gold2);margin-bottom:5px;font-weight:600}
.cf-prev span{font-size:12.5px;color:#E4E7EE;white-space:pre-wrap;display:block;line-height:1.8}
.szl{font-size:11.5px;color:#6F7688;margin:2px 0 0;letter-spacing:.2px}
.cf-note{grid-column:1/-1;font-size:12px;color:#F2A9A9;margin:0}
.cf-note:empty{display:none}
@media (max-width:720px){
 .custom{margin-top:22px;scroll-margin-top:60px}
 .custom .in{grid-template-columns:1fr;padding:20px 15px;gap:14px}
 .custom h2{font-size:20px;line-height:1.45}
 .custom .copy p{font-size:12.5px;margin-bottom:10px}
 .custom ul{display:none}
 .cform{padding:13px;gap:10px;grid-template-columns:1fr}
 .pk{font-size:12px;padding:6px 11px}
 .pick{gap:6px}
 .cf-btn{font-size:13.5px;padding:12px 14px}
 .cf-prev span{font-size:12px}
}
/* makeup empty state */
.subf{display:none;gap:8px;margin:0 0 16px;flex-wrap:wrap}
.subf.is-on{display:flex}
.sfb{border:1px solid #DDD6C6;background:#fff;color:#3A3F4B;border-radius:999px;padding:8px 16px;font-family:inherit;font-size:13px;font-weight:700;cursor:pointer;transition:.16s}
.sfb:hover{border-color:#C9A227}
.sfb.is-on{background:var(--navy);border-color:var(--navy);color:#fff}
.sfb:active{transform:scale(.97)}
.kd-split{display:grid;grid-template-columns:1fr 1fr;gap:12px;max-width:520px;margin:0 auto 16px}
.kd-col{background:rgba(255,255,255,.05);border:1px solid rgba(231,201,106,.28);border-radius:14px;padding:16px 12px;text-align:center}
.kd-col b{display:block;font-family:"El Messiri",serif;font-size:18px;color:#fff;margin-bottom:2px}
.kd-col span{font-size:11.5px;color:#B9C2D8}
.kd-col a{display:inline-block;margin-top:10px;font-size:12px;font-weight:700;color:#E7C96A;border-bottom:1px solid rgba(231,201,106,.45);text-decoration:none}
@media (max-width:420px){.kd-split{grid-template-columns:1fr}}
.mk-empty{grid-column:1/-1;display:none;background:linear-gradient(180deg,#0B1533,#0A1230);border:1px solid rgba(201,162,39,.3);border-radius:18px;padding:34px 28px;color:#fff;position:relative;overflow:hidden;text-align:center}
.mk-empty:before{content:"";position:absolute;inset:0;background:radial-gradient(600px 240px at 50% -30%,rgba(201,162,39,.2),transparent 70%);pointer-events:none}
.mk-empty>*{position:relative;z-index:2}
.mk-ico{width:54px;height:54px;margin:0 auto 12px;border-radius:50%;border:1px solid rgba(231,201,106,.5);display:grid;place-items:center;background:rgba(231,201,106,.08)}
.mk-ico svg{width:26px;height:26px;fill:var(--gold2)}
.mk-tag{display:inline-block;font-size:11.5px;letter-spacing:1px;color:#0B1533;background:linear-gradient(180deg,#E7C96A,#C9A227);padding:4px 11px;border-radius:999px;font-weight:800;margin-bottom:12px}
.mk-empty h3{font-family:"El Messiri",serif;font-size:26px;margin:0 0 8px}
.mk-empty p{margin:0 auto 18px;color:#C3C9D6;font-size:14px;max-width:56ch}
.mk-empty a{display:inline-flex;align-items:center;gap:9px;background:linear-gradient(180deg,#E7C96A,#C9A227);color:#0B1533;padding:12px 20px;border-radius:12px;font-weight:800;font-size:14px}
.mk-empty a svg{width:17px;height:17px;fill:#0B1533}
@media (max-width:720px){
 .mk-empty{padding:24px 16px}
 .mk-empty h3{font-size:20px}
 .mk-empty p{font-size:12.5px;margin-bottom:14px}
 .mk-empty a{font-size:13px;padding:11px 16px;justify-content:center;width:100%}
 .mk-ico{width:46px;height:46px;margin-bottom:10px}
}
/* how to order */
.how{margin-top:30px;background:linear-gradient(180deg,#0B1533,#0A1230);color:#fff;padding:30px 0 32px;position:relative;overflow:hidden}
.how:before{content:"";position:absolute;inset:0;background:radial-gradient(700px 240px at 85% -30%,rgba(201,162,39,.16),transparent 70%)}
.how .wrap{position:relative;z-index:2}
.how h2{font-family:"El Messiri",serif;font-size:23px;margin:0 0 18px}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.step{border:1px solid rgba(255,255,255,.13);border-radius:14px;padding:16px 16px 15px;background:rgba(255,255,255,.04)}
.step b{display:block;font-family:"El Messiri",serif;font-size:16px;color:var(--gold2);margin-bottom:5px}
.step span{font-size:13px;color:#C3C9D6;line-height:1.6}
.step i{font-style:normal;display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;border:1px solid rgba(231,201,106,.5);color:var(--gold2);font-size:12px;margin-bottom:8px}
.band{margin:26px 0 0}
.band .in{background:#fff;border:1px solid #E3DBC9;border-radius:18px;padding:22px 24px;display:flex;align-items:center;justify-content:space-between;gap:18px;box-shadow:0 10px 24px rgba(11,21,51,.05)}
.band h3{font-family:"El Messiri",serif;font-size:21px;margin:0 0 4px;color:#0B1533}
.band p{margin:0;color:#6B7280;font-size:13.5px}
.band a{flex:none;background:linear-gradient(180deg,#12204A,#0B1533);color:#F5E9C6;border:1px solid rgba(201,162,39,.4);padding:12px 18px;border-radius:12px;font-weight:700;font-size:14px;display:inline-flex;align-items:center;gap:8px}
.band a svg{width:16px;height:16px;fill:#4FD07A}
@media (max-width:720px){
 .steps{grid-template-columns:1fr;gap:10px}
 .how{padding:22px 0 24px;margin-top:22px}
 .how h2{font-size:19px;margin-bottom:12px}
 .band .in{flex-direction:column;align-items:stretch;text-align:center;padding:18px}
 .band h3{font-size:18px}
 .band a{justify-content:center}
}
/* customer reviews */
.revs{margin-top:34px}
.rev-sum{display:flex;align-items:center;justify-content:center;gap:16px;background:#fff;border:1px solid #E3DBC9;border-radius:16px;padding:16px 20px;margin:0 auto 16px;max-width:560px;box-shadow:0 8px 20px rgba(11,21,51,.04)}
.rev-big{font-family:"El Messiri",serif;font-size:34px;color:#0B1533;line-height:1;direction:ltr}
.rev-big span{font-size:15px;color:#8C93A6;font-family:"Cairo",sans-serif;margin-inline-start:2px}
.rstars{display:flex;gap:3px;direction:ltr}
.rstars i{display:block;color:#DDD6C6}
.rstars i svg{width:16px;height:16px;fill:currentColor;display:block}
.rstars i.on{color:#E7C96A}
.rev-count{font-size:12.5px;color:#6B7280}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.rev{margin:0;background:#fff;border:1px solid #E3DBC9;border-radius:16px;padding:18px;display:flex;flex-direction:column;gap:10px}
.rev blockquote{margin:0;font-size:13.5px;color:#2A2F3A;line-height:1.85;flex:1}
.rev figcaption{display:flex;align-items:center;gap:8px;font-size:12.5px;color:#0B1533;border-top:1px dashed #E7E0D0;padding-top:10px;flex-wrap:wrap}
.rev figcaption b{font-weight:800}
.rev figcaption span{color:#8A6A16;background:#FBF6E6;border:1px solid #EFE3BF;border-radius:999px;padding:2px 9px;font-size:11.5px}
.rev figcaption .rv-date{color:#7B8296;background:none;border:0;padding:0;font-size:11.5px;margin-inline-start:auto;white-space:nowrap}
@media (max-width:1080px){.grid3{grid-template-columns:repeat(2,1fr)}}
@media (max-width:720px){
 .revs{margin-top:22px}
 .grid3{grid-template-columns:1fr;gap:11px}
 .rev-big{font-size:28px}
 .rev-sum{padding:13px 15px;gap:12px}
 .rev{padding:15px}
}
.rev-empty{margin:0 0 14px;font-size:13.5px;color:#6B7280;text-align:center}
.rev-form{background:#fff;border:1px solid #E3DBC9;border-radius:18px;padding:20px;margin-top:16px;text-align:center;box-shadow:0 10px 24px rgba(11,21,51,.05)}
.rev-form h3{font-family:"El Messiri",serif;font-size:19px;margin:0 0 10px;color:#0B1533}
.rev-form .stars{margin-bottom:2px}
.rev-form .st-lab{margin:0 0 12px}
.rev-form .stars{display:flex;gap:6px;justify-content:center;direction:ltr;margin:2px 0 6px}
.rev-form .stars .st{background:none;border:0;padding:2px;cursor:pointer;color:#DDD6C6;line-height:0;border-radius:8px}
.rev-form .stars .st svg{width:30px;height:30px;fill:currentColor;display:block}
.rev-form .stars .st.is-on{color:#E7C96A}
.rev-form .stars .st:hover{color:#EFD98A}
.rev-form .stars .st:focus-visible{outline:2px solid #C9A227;outline-offset:2px}
.rev-form .st-lab{font-size:12.5px;color:#6B7280}
@media (max-width:720px){.rev-form .stars .st svg{width:27px;height:27px}}
.rev-form .cf-btn{max-width:640px;margin:0 auto;display:flex}
.rev-form .rate-f{max-width:640px}
.rev-form .cf-note{color:#C0392B}
/* ---------- motion ---------- */
.js .card{opacity:0;transform:translateY(16px);transition:opacity .5s cubic-bezier(.22,.61,.36,1),transform .5s cubic-bezier(.22,.61,.36,1),box-shadow .25s,border-color .25s}
.js .card.in{opacity:1;transform:none}
.js .card.in:hover{transform:translateY(-5px)}
.card:hover .ph img{transform:scale(1.05)}
.ph img{transition:transform .7s cubic-bezier(.22,.61,.36,1),opacity .3s}
.order,.hd .cta,.cta-card a,.band a{transition:transform .18s ease,background .18s ease,box-shadow .18s ease}
.order:hover{transform:translateY(-1px)}
.order:active,.hd .cta:active,.cta-card a:active,.band a:active,.cf-btn:active,.chip:active,.pk:active{transform:scale(.97)}
.sw{transition:box-shadow .18s ease,transform .16s ease}
.sw:hover{transform:scale(1.12)}
.sw:active{transform:scale(.88)}
.sw.is-on{animation:swpop .32s ease}
@keyframes swpop{0%{transform:scale(1)}45%{transform:scale(1.22)}100%{transform:scale(1)}}
.st{transition:transform .14s ease,color .14s ease}
.st:active{transform:scale(.88)}
.chip{transition:transform .14s ease,border-color .18s ease,background .18s ease,color .18s ease}
.reveal{opacity:0;transform:translateY(20px);transition:opacity .55s cubic-bezier(.22,.61,.36,1),transform .55s cubic-bezier(.22,.61,.36,1)}
.reveal.in{opacity:1;transform:none}
.js .hero h1,.js .hero p,.js .hero .stats,.js .hero .card-note{animation:up .6s cubic-bezier(.22,.61,.36,1) both}
.js .hero h1{animation-delay:.05s}
.js .hero p{animation-delay:.14s}
.js .hero .stats{animation-delay:.22s}
.js .hero .card-note{animation-delay:.3s}
@keyframes up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes fadeUp{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.mk-empty{animation:fadeUp .4s ease both}
.sec-h h2{transition:color .2s}
@media (prefers-reduced-motion: reduce){
  .js .card,.reveal{opacity:1!important;transform:none!important}
  *,*:before,*:after{animation:none!important;transition:none!important}
  .js .card.in:hover{transform:none!important}
  .card:hover .ph img{transform:none!important}
}
/* offers */
.obar{background:linear-gradient(90deg,#0B1533,#1B2A4A);color:#F5E9C6;font-size:13px;border-bottom:1px solid rgba(231,201,106,.25)}
.obar .wrap{display:flex;align-items:center;gap:12px;justify-content:center;padding:9px 44px;position:relative;flex-wrap:wrap}
.obar b{color:#E7C96A;font-weight:800}
.ob-cta{background:linear-gradient(180deg,#E7C96A,#C9A227);color:#0B1533;padding:5px 13px;border-radius:999px;font-weight:800;font-size:12px;white-space:nowrap;transition:transform .18s ease}
.ob-cta:hover{transform:translateY(-1px)}
.ob-x{position:absolute;inset-inline-end:12px;top:50%;transform:translateY(-50%);background:none;border:0;color:#8F9AB2;font-size:20px;line-height:1;cursor:pointer;padding:4px 6px}
.ob-x:hover{color:#E7C96A}
.offers{padding:24px 0 6px}
.off-cta{display:inline-flex;align-items:center;justify-content:center;gap:9px;margin-top:6px;background:linear-gradient(180deg,#E7C96A,#C9A227);color:#0B1533;border:0;border-radius:12px;padding:13px 22px;font-family:inherit;font-weight:800;font-size:14.5px;cursor:pointer;box-shadow:0 8px 20px rgba(201,162,39,.28);transition:transform .18s ease,box-shadow .18s ease}
.off-cta:hover{transform:translateY(-1px);box-shadow:0 10px 24px rgba(201,162,39,.4)}
.off-cta:active{transform:translateY(0)}
.off-cta svg{width:17px;height:17px;fill:#0B1533;flex:none}
.nav-off{display:inline-flex;align-items:center;gap:7px;background:rgba(231,201,106,.12);border:1px solid rgba(231,201,106,.45);color:#E7C96A;font-weight:800;font-size:13px;padding:8px 14px;border-radius:999px;margin-inline-end:8px;white-space:nowrap;transition:transform .18s ease}
.nav-off:hover{transform:translateY(-1px)}
.nav-badge{background:linear-gradient(180deg,#E7C96A,#C9A227);color:#0B1533;font-size:10.5px;font-weight:900;padding:2px 7px;border-radius:999px;letter-spacing:.2px;line-height:1.5}
.nav-dot{width:7px;height:7px;border-radius:50%;background:#E7C96A;box-shadow:0 0 0 0 rgba(231,201,106,.6);animation:navpulse 2s infinite}
@keyframes navpulse{0%{box-shadow:0 0 0 0 rgba(231,201,106,.55)}70%{box-shadow:0 0 0 7px rgba(231,201,106,0)}100%{box-shadow:0 0 0 0 rgba(231,201,106,0)}}
@media (prefers-reduced-motion: reduce){.nav-dot{animation:none}}
.offers .grid-off{display:flex;flex-wrap:wrap;gap:14px}
.off{flex:1 1 300px;max-width:470px;background:radial-gradient(600px 220px at 90% -20%,rgba(201,162,39,.22),transparent 70%),linear-gradient(180deg,#0B1533,#0A1230);border:1px solid rgba(201,162,39,.35);border-radius:16px;padding:18px;color:#fff;display:flex;flex-direction:column;gap:8px;position:relative;overflow:hidden}
.off .off-tag{align-self:flex-start;font-size:11px;letter-spacing:1px;background:rgba(231,201,106,.14);border:1px solid rgba(231,201,106,.45);color:#E7C96A;border-radius:999px;padding:3px 10px;font-weight:700}
.off h3{font-family:"El Messiri",serif;font-size:20px;margin:0;line-height:1.4}
.off .off-line{font-size:15px;font-weight:800;color:#E7C96A;line-height:1.5}
.off p{margin:0;color:#C3C9D6;font-size:13px;line-height:1.7}
.off .off-until{font-size:12px;color:#9AA6BF}
.off a.off-btn{align-self:flex-start;margin-top:4px;display:inline-flex;align-items:center;gap:8px;background:linear-gradient(180deg,#E7C96A,#C9A227);color:#0B1533;padding:10px 16px;border-radius:11px;font-weight:800;font-size:13px;transition:transform .18s ease}
.off a.off-btn:hover{transform:translateY(-1px)}
.off a.off-btn svg{width:15px;height:15px;fill:#0B1533}
@media (max-width:720px){
 .obar{font-size:11.5px}
 .obar .wrap{padding:8px 38px;gap:8px}
 .ob-cta{font-size:11px;padding:4px 10px}
 .offers{padding:16px 0 2px}
 .off-cta{width:100%;font-size:13.5px;padding:12px 16px}
 .nav-off{font-size:11.5px;padding:6px 11px;margin-inline-end:6px}
 .nav-badge{font-size:9.5px;padding:1px 6px}
 .off{padding:15px}
 .off h3{font-size:17px}
 .off .off-line{font-size:13.5px}
 .off a.off-btn{width:100%;justify-content:center;font-size:12.5px}
}
/* pay / ship / return */
.info{margin-top:34px}
.info .grid3{grid-template-columns:repeat(3,1fr)}
.icard{background:#fff;border:1px solid #E3DBC9;border-radius:16px;padding:18px;display:flex;flex-direction:column;gap:8px;box-shadow:0 8px 20px rgba(11,21,51,.04)}
.icard .ico{width:40px;height:40px;border-radius:12px;background:#FBF6E6;border:1px solid #EFE3BF;display:grid;place-items:center;color:#8A6A16}
.icard .ico svg{width:20px;height:20px;fill:currentColor}
.icard h3{font-family:"El Messiri",serif;font-size:17px;margin:0;color:#0B1533}
.icard p{margin:0;font-size:13px;color:#4B5563;line-height:1.8}
.icard b{color:#0B1533}
.pay-num{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:2px}
.pay-num .num{font-weight:800;font-size:16px;color:#0B1533;direction:ltr;unicode-bidi:isolate;letter-spacing:.5px}
.copy-btn{display:inline-flex;align-items:center;gap:6px;border:1px solid #C9A227;background:#FBF6E6;color:#6B520F;border-radius:999px;padding:6px 12px;font-family:inherit;font-weight:800;font-size:12px;cursor:pointer}
.copy-btn:hover{background:#F6EDD3}
.copy-btn svg{width:14px;height:14px;fill:currentColor}
.info .note{margin:12px 0 0;font-size:12.5px;color:#6B7280;text-align:center}
@media (max-width:900px){.info .grid3{grid-template-columns:1fr}}
/* footer */
footer{margin-top:34px;background:var(--ink);color:#B9C0CE;padding:34px 0 26px}
footer .wrap{display:flex;flex-wrap:wrap;gap:22px;justify-content:space-between;align-items:center;padding-inline:92px}
@media (max-width:720px){footer .wrap{padding-inline:78px;gap:14px}}
footer b{color:#fff;font-family:"El Messiri",serif;font-size:20px;display:block}
footer .tel{color:var(--gold2);direction:ltr;unicode-bidi:isolate;display:inline-block;font-weight:700;font-size:16px}
footer small{display:block;color:#7E8798;margin-top:4px;font-size:12px}
.fab{position:fixed;inset-inline-start:18px;bottom:18px;z-index:40;width:54px;height:54px;border-radius:50%;background:#25D366;display:grid;place-items:center;box-shadow:0 10px 24px rgba(0,0,0,.22)}
.fab svg{width:30px;height:30px;fill:#fff}
.fab{transition:opacity .22s ease,transform .22s ease}
.off-wrap{position:fixed;inset-inline-end:18px;bottom:96px;z-index:59;display:flex;flex-direction:column;align-items:center;gap:5px}
.off-fab{position:relative;width:54px;height:54px;border-radius:50%;padding:0;cursor:pointer;background:linear-gradient(180deg,#16244B,#0B1533);border:1px solid rgba(231,201,106,.65);color:#E7C96A;display:grid;place-items:center;box-shadow:0 12px 26px rgba(11,21,51,.30);transition:transform .16s ease,box-shadow .16s ease}
.fab-lab{font-size:10.5px;font-weight:800;line-height:1.7;color:#0B1533;background:rgba(255,253,248,.94);border:1px solid rgba(201,162,39,.45);border-radius:999px;padding:1px 8px;white-space:nowrap;box-shadow:0 2px 8px rgba(11,21,51,.14);pointer-events:none}
/* العروض overlay */
.off-sheet{position:fixed;inset:0;z-index:90;display:flex;align-items:flex-end;justify-content:center}
.off-sheet[hidden]{display:none}
.off-sheet-bd{position:absolute;inset:0;background:rgba(5,10,24,.58)}
.off-sheet-in{position:relative;width:100%;max-width:680px;max-height:84vh;overflow:auto;-webkit-overflow-scrolling:touch;background:#FFFDF8;border-radius:22px 22px 0 0;box-shadow:0 -22px 60px rgba(5,10,24,.38);animation:sheetUp .26s cubic-bezier(.22,.61,.36,1) both}
@keyframes sheetUp{from{transform:translateY(26px);opacity:.6}to{transform:none;opacity:1}}
.off-sheet-top{position:sticky;top:0;z-index:2;display:flex;flex-direction:column;align-items:center;gap:6px;padding:10px 56px 10px;background:#FFFDF8;border-bottom:1px solid #EFE9DA}
.off-grab{width:44px;height:4px;border-radius:999px;background:#DDD6C6}
.off-sheet-ttl{font-family:"El Messiri",serif;font-size:17px;color:#0B1533;line-height:1.3}
.off-sheet .sec-h{display:none}
.off-sheet-x{position:absolute;inset-inline-start:12px;top:50%;transform:translateY(-50%);width:34px;height:34px;border-radius:50%;border:1px solid #E3DBC9;background:#fff;display:grid;place-items:center;cursor:pointer}
.off-sheet-x svg{width:16px;height:16px;fill:#0B1533}
.off-sheet-x:hover{background:#FBF6E6}
.off-sheet-body{padding:0 0 22px}
.off-sheet .offers{padding:6px 0 2px}
.off-sheet .offers .wrap{padding:0 18px}
html.off-open{overflow:hidden}
/* lightbox */
.lb{position:fixed;inset:0;z-index:95;display:flex;align-items:center;justify-content:center;background:rgba(4,8,20,.95)}
.lb[hidden]{display:none}
.lb-bd{position:absolute;inset:0}
.lb-fig{position:relative;z-index:2;margin:0;max-width:100vw;max-height:100vh;display:flex;flex-direction:column;align-items:center;gap:10px;padding:56px 12px 16px}
.lb-fig img{max-width:100%;max-height:calc(100vh - 168px);width:auto;height:auto;border-radius:14px;object-fit:contain;background:#0B1533;touch-action:pan-y;user-select:none;-webkit-user-drag:none}
.lb-fig figcaption{text-align:center;color:#F5E9C6;font-size:12.5px;line-height:1.7;max-width:92vw}
.lb-fig figcaption b{display:block;font-family:"El Messiri",serif;font-size:15px;color:#fff}
.lb-x{position:absolute;top:14px;inset-inline-start:14px;z-index:3;width:40px;height:40px;border-radius:50%;border:1px solid rgba(255,255,255,.25);background:rgba(11,21,51,.75);color:#fff;display:grid;place-items:center;cursor:pointer}
.lb-x svg{width:17px;height:17px;fill:currentColor}
.lb-nav{position:absolute;top:50%;transform:translateY(-50%);z-index:3;width:40px;height:40px;border-radius:50%;border:1px solid rgba(255,255,255,.25);background:rgba(11,21,51,.75);color:#fff;display:grid;place-items:center;cursor:pointer}
.lb-nav[hidden]{display:none}
.lb-prev{inset-inline-end:8px}
.lb-next{inset-inline-start:8px}
.lb-nav svg{width:20px;height:20px;fill:currentColor}
.ph{cursor:zoom-in}
html.lb-open{overflow:hidden}
@media (min-width:721px){.off-sheet{align-items:center}.off-sheet-in{border-radius:22px;max-height:82vh}}
@media (prefers-reduced-motion: reduce){.off-sheet-in{animation:none}}
.off-fab:hover{transform:translateY(-2px);box-shadow:0 16px 30px rgba(11,21,51,.36)}
.off-fab:active{transform:scale(.95)}
.off-fab svg{width:24px;height:24px;fill:currentColor}
.off-fab .new{position:absolute;top:-5px;inset-inline-end:-6px;background:linear-gradient(180deg,#E7C96A,#C9A227);color:#0B1533;font-size:9.5px;font-weight:900;padding:2px 6px;border-radius:999px;border:2px solid #FFFDF8;line-height:1.4}
html{scroll-behavior:smooth}
@media (prefers-reduced-motion: reduce){html{scroll-behavior:auto}}
.fab.away{opacity:0;transform:translateY(16px);pointer-events:none}
@media (max-width:1080px){.grid{grid-template-columns:repeat(3,1fr)}.hero{grid-template-columns:1fr}.hero h1{font-size:40px}.hero .card-note{display:none}}
@media (max-width:720px){
 .cta-card{padding:20px;gap:9px}
 .cta-card h3{font-size:18px}
 .cta-card p{font-size:12.5px}
 .cta-card a{align-self:stretch;justify-content:center;font-size:12.5px}
 .wrap{padding:0 14px}
 .strip .wrap{height:34px;font-size:11px;gap:8px}
 .strip .hide-s{display:none}
 .hd{padding:12px 0}
 .mark{width:40px;height:40px;font-size:20px}
 .bn b{font-size:18px}
 .hd .cta span{display:none}
 .hd .cta{padding:9px 11px}
 .hero{padding:8px 0 22px;gap:16px}
 .hero h1{font-size:33px}
 .hero p{font-size:14px}
 .stats{gap:8px}
 .stat{padding:8px 12px;min-width:84px}
 .stat b{font-size:18px}
 .grid{grid-template-columns:repeat(2,1fr);gap:11px}
 .cb{padding:10px}
 .cb h3{font-size:12.5px;min-height:3.2em}
 .sw{width:17px;height:17px}
 .sw-row{gap:4px}
 .cf{flex-direction:column;align-items:stretch;gap:7px}
 .order{justify-content:center;width:100%;font-size:11.5px;padding:8px 6px}
 .price{font-size:11.5px;text-align:center}
 .badge{font-size:10px;padding:3px 7px;top:7px;inset-inline-start:7px}
 .sec-h h2{font-size:21px}
 .sec-h p{display:none}
 .fab{width:48px;height:48px;bottom:14px;inset-inline-start:14px}
 .off-wrap{bottom:92px;inset-inline-end:14px;gap:4px}
 .off-fab{width:50px;height:50px}
 .off-fab svg{width:22px;height:22px}
 .fab-lab{font-size:9.5px;padding:0 6px}
}
"""

JS = """
function initCards(){
document.querySelectorAll('.sw').forEach(function(b){
  if(b.dataset.bound) return; b.dataset.bound='1';
  b.addEventListener('click',function(){
    var card=b.closest('.card');
    card.querySelectorAll('.sw').forEach(function(x){x.classList.remove('is-on')});
    b.classList.add('is-on');
    if(b.dataset.img){
      var im=card.querySelector('.ph img');
      im.style.opacity=0;
      var n=new Image();
      n.onload=function(){im.src=n.src;im.style.opacity=1};
      n.src='img/'+b.dataset.img;
    }
    var a=card.querySelector('.order');
    var sl=card.querySelector('.sel b'); if(sl) sl.textContent=b.dataset.colour;
    var name=card.dataset.name, pr=card.dataset.price, mk=card.dataset.cat==='makeup';
    var msg='أهلاً لوليتا ستور، عايز أطلب: '+name+' — '+(mk?'درجة':'لون')+' '+b.dataset.colour+'.';
    if(pr) msg+=' السعر: '+pr+' جنيه.';
    var sz=card.dataset.sizes;
    if(sz) msg+=' المقاسات المتاحة: '+sz.split(',').join(' / ')+'.';
    if(!mk) msg+=' المقاس:';
    a.href='https://wa.me/201554928877?text='+encodeURIComponent(msg);
  });
});
}
initCards();
(function(){
  var fab=document.querySelector('.fab');
  if(!fab) return;
  var btns=[].slice.call(document.querySelectorAll('.order')).concat([].slice.call(document.querySelectorAll('.custom .in'))), raf=null;
  function upd(){
    raf=null;
    var f=fab.getBoundingClientRect(), hit=false, i, b;
    for(i=0;i<btns.length;i++){
      b=btns[i].getBoundingClientRect();
      if(!b.width) continue;
      if(b.right>f.left-8 && b.left<f.right+8 && b.bottom>f.top-8 && b.top<f.bottom+8){hit=true;break;}
    }
    fab.classList.toggle('away',hit);
  }
  function sched(){ if(raf===null) raf=requestAnimationFrame(upd); }
  window.addEventListener('scroll',sched,{passive:true});
  window.addEventListener('resize',sched);
  window.__fabUpd=sched;
  upd();
})();
/* storefront reads products from Supabase; the static grid stays as the fallback */
(function(){
  var SB=__SB_URL__, KEY=__SB_KEY__;
  if(!SB||!KEY) return;
  var grid=document.getElementById('grid'); if(!grid) return;
  var WA='__WA__';
  function esc(t){ return String(t==null?'':t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
  function imgUrl(f){ if(!f) return ''; return /^https?:/i.test(f)?f:('img/'+f); }
  function waLink(name,colour,price,cat,sizes){
    var unit=(cat==='makeup')?'درجة':'لون';
    var msg='أهلاً لوليتا ستور، عايز أطلب: '+name+' — '+unit+' '+colour+'.';
    if(price) msg+=' السعر: '+price+' جنيه.';
    if(sizes&&sizes.length) msg+=' المقاسات المتاحة: '+sizes.join(' / ')+'.';
    if(cat!=='makeup') msg+=' المقاس:';
    return 'https://wa.me/'+WA+'?text='+encodeURIComponent(msg);
  }
  var STAR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.6-6.1c-.3-.1-1.6-.8-1.8-.9s-.4-.1-.6.1-.7.9-.9 1.1-.4.2-.7.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.6-1.2.1-.2 0-.4 0-.5s-.6-1.5-.9-2-.5-.4-.6-.4h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.1 4.5c1.9.7 2.3.6 2.7.6a3 3 0 0 0 2-1.4 2.4 2.4 0 0 0 .2-1.4c-.1-.1-.3-.2-.6-.3Z"/></svg>';
  function card(p){
    var cols=p.colours||[], n=cols.length, cat=p.cat||'dresses', sizes=p.sizes||[];
    var mk=(cat==='makeup');
    var count = mk ? (n===1?'درجة واحدة':(n===2?'درجتين':n+' درجات')) : (n===1?'لون واحد':(n===2?'لونين':n+' ألوان'));
    var unit = mk ? 'الدرجة' : 'اللون';
    var leadIdx=0; for(var i=0;i<n;i++){ if(cols[i]&&cols[i].img){ leadIdx=i; break; } }
    var lead=cols[leadIdx]||{img:''};
    var sw='';
    for(var j=0;j<n;j++){
      var c=cols[j];
      sw+='<button class="sw'+(j===leadIdx?' is-on':'')+'" type="button" data-img="'+esc(c.img||'')+'" data-colour="'+esc(c.name)+'" style="--c:'+esc(c.hex||'#ccc')+'" title="'+esc(c.name)+'" aria-label="'+esc(c.name)+'"></button>';
    }
    var price = p.price ? ('<span class="price"><b>'+p.price+'</b> جنيه</span>') : '<span class="price"><span class="tbd">السعر على واتساب</span></span>';
    var first=cols[0]||{name:''};
    return '<article class="card" data-cat="'+esc(cat)+'" data-sub="'+esc(p.sub||'')+'" data-name="'+esc(p.name)+'" data-price="'+(p.price||'')+'" data-sizes="'+esc(sizes.join(','))+'">'
      +'<div class="ph"><img src="'+esc(imgUrl(lead.img))+'" alt="'+esc(p.name)+(lead.name?(' — '+esc(lead.name)):'')+' — لوليتا ستور" loading="lazy"><span class="badge">'+count+'</span></div>'
      +'<div class="cb"><h3>'+esc(p.name)+'</h3>'
      +(n>1?'<div class="sw-row">'+sw+'</div>':'')
      +(n>1?'<div class="sel">'+unit+': <b>'+esc(first.name)+'</b></div>':'')
      +(sizes.length?'<div class="szl">المقاسات: '+esc(sizes.join(' · '))+'</div>':'')
      +'<div class="cf">'+price
      +'<a class="order" href="'+waLink(p.name,first.name,p.price,cat,sizes)+'" target="_blank" rel="noopener">'+STAR+'اطلب على واتساب</a>'
      +'</div></div></article>';
  }
  fetch(SB.replace(/\/$/,'')+'/rest/v1/products?select=name,cat,sub,price,sizes,colours,position&active=eq.true&order=position.asc',{headers:{apikey:KEY}})
    .then(function(r){ return r.ok?r.json():null; })
    .then(function(rows){
      if(!rows||!rows.length) return;
      try{
        var html=rows.map(card).join('');
        var anchor=grid.querySelector('#mk-empty')||grid.querySelector('#kd-empty')||grid.querySelector('#cta-card');
        var old=[].slice.call(grid.querySelectorAll('.card'));
        var tmp=document.createElement('div'); tmp.innerHTML=html;
        var fresh=[].slice.call(tmp.children);
        fresh.forEach(function(c){ grid.insertBefore(c,anchor||null); });
        old.forEach(function(c){ if(c.parentNode) c.parentNode.removeChild(c); });
        fresh.forEach(function(c){ c.classList.add('in'); });
        initCards();
        var sc=document.getElementById('sec-count');
        var nc=rows.reduce(function(a,p){return a+((p.colours||[]).length);},0);
        if(sc) sc.textContent=rows.length+' موديل — '+nc+' لون';
        var st=document.querySelectorAll('.stats .stat b');
        if(st.length>1){ st[0].textContent=rows.length; st[1].textContent=nc; }
        var kids=rows.filter(function(p){return p.cat==='kids';}).length;
        var sf=document.getElementById('subf'); if(sf&&kids>0) sf.classList.add('is-on');
      }catch(e){}
    })
    .catch(function(){});
})();
var SEC0=document.getElementById('sec-count'), ALL_COUNT=SEC0?SEC0.textContent:'';
document.querySelectorAll('.chip[data-f]').forEach(function(c){
  c.addEventListener('click',function(){
    document.querySelectorAll('.chip[data-f]').forEach(function(x){x.classList.remove('is-on')});
    c.classList.add('is-on');
    var f=c.dataset.f;
    document.querySelectorAll('.card').forEach(function(card){
      card.style.display=(f==='all'||card.dataset.cat===f)?'':'none';
    });
    var cc=document.getElementById('cta-card');
    if(cc){cc.style.display=(f==='all')?'':'none';}
    var me=document.getElementById('mk-empty');
    if(me){me.style.display=(f==='makeup')?'block':'none';}
    var kd=document.getElementById('kd-empty');
    if(kd){kd.style.display=(f==='kids')?'block':'none';}
    var sf=document.getElementById('subf');
    if(sf){
      var kn=document.querySelectorAll('.card[data-cat="kids"]').length;
      sf.classList.toggle('is-on', f==='kids' && kn>0);
      sf.querySelectorAll('.sfb').forEach(function(b){b.classList.toggle('is-on', b.dataset.s==='all')});
    }
    var sc=document.getElementById('sec-count');
    if(sc){
      if(f==='all'){sc.textContent=ALL_COUNT;}
      else if(f==='makeup' && me){sc.textContent='جاي قريب';}
      else {
        var nvis=[].slice.call(document.querySelectorAll('.card')).filter(function(c){return c.dataset.cat===f;}).length;
        sc.textContent=nvis+' موديل';
      }
    }
    if(window.__fabUpd) window.__fabUpd();
    if(window.__fillTail) window.__fillTail();
    if(window.__restagger) window.__restagger();
  });
});
(function(){
  var sf=document.getElementById('subf'); if(!sf) return;
  sf.addEventListener('click',function(e){
    var b=e.target.closest('.sfb'); if(!b) return;
    sf.querySelectorAll('.sfb').forEach(function(x){x.classList.remove('is-on')});
    b.classList.add('is-on');
    var s=b.dataset.s;
    document.querySelectorAll('.card[data-cat="kids"]').forEach(function(card){
      card.style.display=(s==='all'||card.dataset.sub===s)?'':'none';
    });
    var sc=document.getElementById('sec-count');
    if(sc){
      var n=[].slice.call(document.querySelectorAll('.card[data-cat="kids"]')).filter(function(c){return c.style.display!=='none'}).length;
      sc.textContent=n+' موديل';
    }
    if(window.__fabUpd) window.__fabUpd();
    if(window.__restagger) window.__restagger();
  });
})();
(function(){
  var grid=document.getElementById('grid'); if(!grid) return;
  function fill(){
    var cc=document.getElementById('cta-card'); if(!cc) return;
    cc.style.gridColumn='';
    if(cc.style.display==='none') return;
    var n=[].slice.call(grid.querySelectorAll('.card')).filter(function(c){return c.style.display!=='none'}).length+1;
    var cols=getComputedStyle(grid).gridTemplateColumns.split(' ').filter(Boolean).length;
    var rem=n%cols;
    if(rem) cc.style.gridColumn='span '+(cols-rem+1);
  }
  window.__fillTail=fill;
  window.addEventListener('resize',fill);
  fill();
})();
(function(){
  var f=document.getElementById('cf'); if(!f) return;
  var send=document.getElementById('cf-send'), prev=document.getElementById('cf-prev'),
      note=document.getElementById('cf-note'), ta=document.getElementById('cf-note-in');
  function picked(g){
    var b=f.querySelector('.pk.is-on[data-group="'+g+'"]');
    return b?b.dataset.label:'';
  }
  function msg(){
    var t=picked('type'); if(!t) return '';
    var m='أهلاً لوليتا ستور، عندي طلب على مزاجي.\\nنوع القطعة: '+t;
    var s=picked('size'); if(s) m+='\\nالمقاس: '+s;
    var c=picked('colour'); if(c) m+='\\nاللون: '+c;
    var b=picked('budget'); if(b) m+='\\nالميزانية: '+b;
    var n=(ta&&ta.value||'').trim(); if(n) m+='\\nملاحظات: '+n;
    return m;
  }
  function upd(){
    var m=msg();
    prev.textContent=m||'اختار نوع القطعة، وهتشوف الرسالة هنا قبل ما تبعتها.';
    send.href='https://wa.me/201554928877?text='+encodeURIComponent(m||'أهلاً لوليتا ستور، عندي طلب على مزاجي.');
    note.textContent='';
  }
  f.querySelectorAll('.pk').forEach(function(b){
    b.addEventListener('click',function(){
      var g=b.dataset.group;
      if(b.classList.contains('is-on')){ b.classList.remove('is-on'); }
      else {
        f.querySelectorAll('.pk[data-group="'+g+'"]').forEach(function(x){x.classList.remove('is-on')});
        b.classList.add('is-on');
      }
      upd();
    });
  });
  if(ta) ta.addEventListener('input',upd);
  f.addEventListener('submit',function(e){e.preventDefault()});
  send.addEventListener('click',function(e){
    if(!msg()){e.preventDefault();note.textContent='اختار نوع القطعة الأول، وبعدها ابعت.';var t=f.querySelector('.pk[data-group="type"]');if(t)t.focus();}
  });
  upd();
})();
(function(){
  var SB_URL=__SB_URL__, SB_KEY=__SB_KEY__;
  if(!SB_URL||!SB_KEY) return;
  var API=SB_URL.replace(/\/$/,'')+'/rest/v1/reviews';
  var H={'apikey':SB_KEY,'Authorization':'Bearer '+SB_KEY,'Content-Type':'application/json'};
  var list=document.getElementById('rev-list'), sum=document.getElementById('rev-sum'),
      avg=document.getElementById('rev-avg'), avgStars=document.getElementById('rev-avg-stars'),
      count=document.getElementById('rev-count'), empty=document.getElementById('rev-empty');
  if(!list) return;
  var box=document.getElementById('rv-stars'),
      sts=[].slice.call(box.querySelectorAll('.st')),
      lab=document.getElementById('rv-lab'), send=document.getElementById('rv-send'),
      note=document.getElementById('rv-note'), nm=document.getElementById('rv-name'), tx=document.getElementById('rv-text');
  var val=0, LABS=['مش حلو','مقبول','كويس','حلو أوي','ممتاز'];
  var STAR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6.1 6.7.9-4.9 4.6 1.2 6.6L12 17.7 6.1 20.8l1.2-6.6L2.4 9.6l6.7-.9L12 2.6Z"/></svg>';

  function starsRow(n,cls){
    var w=document.createElement('div'); w.className=cls||'rstars';
    for(var i=0;i<5;i++){ var it=document.createElement('i'); if(i<n) it.className='on'; it.innerHTML=STAR; w.appendChild(it); }
    return w;
  }
  function clean(t){
    t=(t||'').replace(/\s+/g,' ').trim();
    t=t.replace(/(https?:\/\/|www\.)\S+/gi,'').replace(/\S+@\S+\.\S+/g,'').replace(/\+?\d[\d\s\-]{6,}\d/g,'');
    return t.replace(/\s+/g,' ').trim();
  }
  function cnt(n){
    if(n===1) return 'تقييم واحد من عملاء لوليتا ستور';
    if(n===2) return 'تقييمين من عملاء لوليتا ستور';
    if(n>=3&&n<=10) return n+' تقييمات من عملاء لوليتا ستور';
    return n+' تقييم من عملاء لوليتا ستور';
  }
  function render(rows){
    list.textContent='';
    rows.forEach(function(r){
      var f=document.createElement('figure'); f.className='rev';
      f.appendChild(starsRow(r.stars));
      var q=document.createElement('blockquote'); q.textContent=r.body; f.appendChild(q);
      var cap=document.createElement('figcaption');
      var b=document.createElement('b'); b.textContent=r.name||'عميل'; cap.appendChild(b);
      if(r.created_at){
        var d=new Date(r.created_at);
        if(!isNaN(d.getTime())){
          var ds=document.createElement('span'); ds.className='rv-date';
          try{ ds.textContent=d.toLocaleDateString('ar-EG-u-nu-latn',{day:'numeric',month:'long',year:'numeric'}); }
          catch(e){ ds.textContent=d.toLocaleDateString(); }
          cap.appendChild(ds);
        }
      }
      f.appendChild(cap);
      list.appendChild(f);
    });
    if(rows.length){
      var s=0; rows.forEach(function(r){s+=r.stars;});
      var a=Math.round(s/rows.length*10)/10;
      avg.textContent=(a%1===0)?String(a):a.toFixed(1);
      avgStars.textContent='';
      var row=starsRow(Math.round(a));
      while(row.firstChild) avgStars.appendChild(row.firstChild);
      count.textContent=cnt(rows.length);
      sum.style.display='';
      empty.style.display='none';
    } else {
      sum.style.display='none';
      empty.style.display='';
    }
  }
  function load(){
    fetch(API+'?select=name,stars,body,created_at&order=created_at.desc&limit=60',{headers:{'apikey':SB_KEY}})
      .then(function(r){ return r.ok?r.json():[]; })
      .then(render)
      .catch(function(){ empty.textContent='مش قادرين نحمّل التقييمات دلوقتي، حاول تحدّث الصفحة.'; });
  }
  sts.forEach(function(s,i){
    s.addEventListener('click',function(){
      val=i+1;
      sts.forEach(function(x,j){ x.classList.toggle('is-on', j<=i); x.classList.remove('pop'); });
      s.classList.add('pop');
      lab.textContent=LABS[i]+' — '+val+' من 5';
      note.textContent='';
    });
  });
  function tooSoon(){
    try{
      var now=Date.now(), last=+(localStorage.getItem('rvLast')||0), day=+(localStorage.getItem('rvDay')||0), n=+(localStorage.getItem('rvN')||0);
      if(now-last < 10*60*1000) return 'استنى شوية قبل ما تكتب تقييم تاني.';
      if(now-day > 24*60*60*1000){ localStorage.setItem('rvDay',now); localStorage.setItem('rvN','0'); n=0; }
      if(n>=3) return 'وصلنا منك تقييمات كتير النهاردة، جرب بكرة.';
    }catch(e){}
    return '';
  }
  function markSent(){
    try{
      localStorage.setItem('rvLast',Date.now());
      localStorage.setItem('rvN',String((+(localStorage.getItem('rvN')||0))+1));
    }catch(e){}
  }
  send.addEventListener('click',function(){
    var wait=tooSoon(); if(wait){ note.textContent=wait; return; }
    var body=clean(tx.value), name=clean(nm.value).slice(0,20);
    if(!val){ note.textContent='اختار النجوم الأول.'; return; }
    if(body.length<3){ note.textContent='اكتب رأيك في كلمتين على الأقل.'; return; }
    send.disabled=true; note.textContent='بنبعت…';
    fetch(API,{method:'POST',headers:Object.assign({'Prefer':'return=minimal'},H),
      body:JSON.stringify({name:name||'عميل',stars:val,body:body})})
      .then(function(r){
        send.disabled=false;
        if(!r.ok) throw new Error(r.status);
        markSent();
        tx.value=''; nm.value=''; val=0;
        sts.forEach(function(x){x.classList.remove('is-on')});
        lab.textContent='دوس على النجوم';
        note.style.color='#1E7A4C'; note.textContent='شكراً! تقييمك ظهر على الموقع.';
        load();
      })
      .catch(function(){ send.disabled=false; note.style.color='#C0392B'; note.textContent='مش قادرين نبعت دلوقتي، جرب تاني أو ابعته على واتساب.'; });
  });
  load();
})();
(function(){
  var rm=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('js');
  if(rm||!('IntersectionObserver' in window)) return;
  var cards=[].slice.call(document.querySelectorAll('.card'));
  cards.forEach(function(c,i){ c.style.transitionDelay=((i%4)*55)+'ms'; });
  var io=new IntersectionObserver(function(es){
    es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
  },{rootMargin:'0px 0px -6% 0px',threshold:0.05});
  cards.forEach(function(c){ io.observe(c); });
  var secs=[].slice.call(document.querySelectorAll('.custom .in, .how .wrap, .band .in, .revs .wrap, .rev-form'));
  secs.forEach(function(x){ x.classList.add('reveal'); });
  var io2=new IntersectionObserver(function(es){
    es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io2.unobserve(e.target); } });
  },{threshold:0.07});
  secs.forEach(function(x){ io2.observe(x); });
  window.__restagger=function(){
    var vis=[].slice.call(document.querySelectorAll('.card')).filter(function(c){return c.style.display!=='none'});
    vis.forEach(function(c,i){ c.classList.remove('in'); c.style.transitionDelay=((i%4)*45)+'ms'; });
    requestAnimationFrame(function(){ requestAnimationFrame(function(){
      vis.forEach(function(c){ c.classList.add('in'); });
    }); });
  };
})();
(function(){
  var sheet=document.getElementById('off-sheet'), op=document.getElementById('off-fab'),
      x=document.getElementById('off-sheet-x'), bd=document.getElementById('off-sheet-bd');
  if(!sheet||!op) return;
  var last=null;
  function open(){
    last=document.activeElement;
    sheet.hidden=false;
    document.documentElement.classList.add('off-open');
    if(x&&x.focus) x.focus();
  }
  function close(){
    sheet.hidden=true;
    document.documentElement.classList.remove('off-open');
    if(last&&last.focus){ try{ last.focus(); }catch(e){} }
  }
  op.addEventListener('click',open);
  if(x) x.addEventListener('click',close);
  if(bd) bd.addEventListener('click',close);
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&!sheet.hidden) close(); });
  [].slice.call(document.querySelectorAll('[data-offers-open]')).forEach(function(el){
    el.addEventListener('click',function(e){ e.preventDefault(); open(); });
  });
  window.__offOpen=open;
})();
(function(){
  var b=document.getElementById('vc-copy'), n=document.getElementById('vc-num'), t=document.getElementById('vc-copy-t');
  if(!b||!n) return;
  b.addEventListener('click',function(){
    var v=n.textContent.trim();
    function done(){ if(t){ t.textContent='اتنسخ ✓'; setTimeout(function(){ t.textContent='انسخ'; },2200); } }
    if(navigator.clipboard&&navigator.clipboard.writeText){
      navigator.clipboard.writeText(v).then(done).catch(fallback);
    } else { fallback(); }
    function fallback(){
      try{
        var r=document.createRange(); r.selectNodeContents(n);
        var sel=window.getSelection(); sel.removeAllRanges(); sel.addRange(r);
        document.execCommand('copy'); done();
      }catch(e){ if(t) t.textContent=v; }
    }
  });
})();
(function(){
  var a=document.getElementById('off-ask'); if(!a) return;
  a.addEventListener('click',function(){
    var u=a.getAttribute('data-wa');
    if(u) window.open(u,'_blank','noopener');
  });
})();
(function(){
  var x=document.getElementById('ob-x'); if(!x) return;
  x.addEventListener('click',function(){
    var b=document.getElementById('obar');
    if(b) b.style.display='none';
    try{
      var t=document.querySelector('#obar .ob-txt b');
      localStorage.setItem('obar:'+(t?t.textContent.slice(0,40):''),'1');
    }catch(e){}
  });
})();
(function(){
  var lb=document.getElementById('lb'), im=document.getElementById('lb-img'),
      nm=document.getElementById('lb-name'), mt=document.getElementById('lb-meta'),
      x=document.getElementById('lb-x'), bd=document.getElementById('lb-bd'),
      pv=document.getElementById('lb-prev'), nx=document.getElementById('lb-next');
  if(!lb||!im) return;
  var list=[], idx=0, last=null, title='';
  function show(){
    var it=list[idx]; if(!it) return;
    im.src='img/'+it.img;
    im.alt=title+(it.colour?' — '+it.colour:'');
    nm.textContent=title;
    mt.textContent=(it.colour?it.colour+' · ':'')+(idx+1)+' / '+list.length;
    var multi=list.length>1;
    if(pv) pv.hidden=!multi;
    if(nx) nx.hidden=!multi;
  }
  function open(card){
    var h3=card.querySelector('h3');
    title=card.getAttribute('data-name')||(h3?h3.textContent.trim():'');
    var sws=[].slice.call(card.querySelectorAll('.sw'));
    if(sws.length){
      list=sws.map(function(s){return {img:s.getAttribute('data-img'),colour:s.getAttribute('data-colour')||''};});
      idx=0;
      sws.forEach(function(s,i){ if(s.classList.contains('is-on')) idx=i; });
    } else {
      var i0=card.querySelector('.ph img');
      list=[{img:i0?i0.getAttribute('src').replace(/^img\//,''):'',colour:''}];
      idx=0;
    }
    list=list.filter(function(o){return o.img;});
    if(!list.length) return;
    last=document.activeElement;
    lb.hidden=false;
    document.documentElement.classList.add('lb-open');
    show();
    if(x&&x.focus){ try{ x.focus(); }catch(e){} }
  }
  function close(){
    lb.hidden=true;
    document.documentElement.classList.remove('lb-open');
    im.removeAttribute('src');
    if(last&&last.focus){ try{ last.focus(); }catch(e){} }
  }
  function go(d){ if(list.length<2) return; idx=(idx+d+list.length)%list.length; show(); }
  document.addEventListener('click',function(e){
    var ph=e.target&&e.target.closest?e.target.closest('.ph'):null;
    if(!ph) return;
    var card=ph.closest('.card');
    if(!card) return;
    e.preventDefault();
    open(card);
  });
  if(x) x.addEventListener('click',function(e){ e.preventDefault(); close(); });
  if(bd) bd.addEventListener('click',close);
  if(pv) pv.addEventListener('click',function(e){ e.preventDefault(); go(-1); });
  if(nx) nx.addEventListener('click',function(e){ e.preventDefault(); go(1); });
  document.addEventListener('keydown',function(e){
    if(lb.hidden) return;
    if(e.key==='Escape') close();
    else if(e.key==='ArrowLeft') go(1);
    else if(e.key==='ArrowRight') go(-1);
  });
  var sx=0, sy=0, track=false;
  lb.addEventListener('touchstart',function(e){
    if(e.touches.length!==1) return;
    sx=e.touches[0].clientX; sy=e.touches[0].clientY; track=true;
  },{passive:true});
  lb.addEventListener('touchend',function(e){
    if(!track) return; track=false;
    var t=e.changedTouches[0]; if(!t) return;
    var dx=t.clientX-sx, dy=t.clientY-sy;
    if(Math.abs(dx)>42 && Math.abs(dx)>Math.abs(dy)*1.2){ go(dx<0?1:-1); }
  });
  window.__lbOpen=function(){ var c=document.querySelector('.card'); if(c) open(c); };
})();
"""

def pick_chips(group, items):
    return "".join('<button type="button" class="pk" data-group="%s" data-label="%s">%s</button>'
                   % (group, html.escape(lbl), html.escape(txt)) for lbl, txt in items)

type_chips = pick_chips("type", [(l, l) for k, l in CATS if k not in ("all", "kids")]
                         + [("أطفال — ولاد", "أطفال — ولاد"), ("أطفال — بنات", "أطفال — بنات")]
                         + [("حاجة تانية", "حاجة تانية")])
size_chips = pick_chips("size", [(s, s) for s in ["S", "M", "L", "XL", "2XL", "3XL"]])
colour_chips = pick_chips("colour", [(c, c) for c in ["أسود", "أبيض", "بيج", "بني", "كحلي", "أخضر", "نبيتي", "بمبي", "موف"]])
budget_chips = pick_chips("budget", [(b, b) for b in ["أقل من 500 جنيه", "500 ل 750 جنيه", "750 ل 1000 جنيه", "1000 ل 1500 جنيه", "أكتر من 1500 جنيه"]])

MK_MSG = urllib.parse.quote("أهلاً لوليتا ستور، عايز أعرف عن قسم المكياج — إمتى بينزل وإيه المتاح؟")
MK_BLOCK = f"""<div class="mk-empty" id="mk-empty">
      <div class="mk-ico"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l1.7 4.9 4.9 1.7-4.9 1.7L12 15.2l-1.7-4.9L5.4 8.6l4.9-1.7L12 2Z"/><path d="M18.5 14.5l.9 2.6 2.6.9-2.6.9-.9 2.6-.9-2.6-2.6-.9 2.6-.9.9-2.6Z"/></svg></div>
      <span class="mk-tag">قريب جداً</span>
      <h3>قسم المكياج جاي قريب</h3>
      <p>بنجهز أول تشكيلة مكياج في لوليتا ستور — أحمر شفاه، كحل، فاونديشن وغيرهم. عايز تعرف أول ما ينزل؟ ابعتلنا على واتساب وإحنا نبلغك بالمتاح أول واحد.</p>
      <a href="https://wa.me/{WA}?text={MK_MSG}" target="_blank" rel="noopener">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.6-6.1c-.3-.1-1.6-.8-1.8-.9s-.4-.1-.6.1-.7.9-.9 1.1-.4.2-.7.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.6-1.2.1-.2 0-.4 0-.5s-.6-1.5-.9-2-.5-.4-.6-.4h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.1 4.5c1.9.7 2.3.6 2.7.6a3 3 0 0 0 2-1.4 2.4 2.4 0 0 0 .2-1.4c-.1-.1-.3-.2-.6-.3Z"/></svg>
        اسألنا عن المكياج على واتساب
      </a>
    </div>""" if MK_COUNT == 0 else ""

# ===== قسم الأطفال (ولاد / بنات) =====
KIDS_MSG_BOYS = urllib.parse.quote("أهلاً لوليتا ستور، عايز أعرف عن قسم أطفال ولاد — إمتى بينزل وإيه المتاح؟")
KIDS_MSG_GIRLS = urllib.parse.quote("أهلاً لوليتا ستور، عايز أعرف عن قسم أطفال بنات — إمتى بينزل وإيه المتاح؟")
KD_BLOCK = "" if KIDS_COUNT else f"""<div class="mk-empty" id="kd-empty">
      <div class="mk-ico"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l1.7 4.9 4.9 1.7-4.9 1.7L12 15.2l-1.7-4.9L5.4 8.6l4.9-1.7L12 2Z"/><path d="M18.5 14.5l.9 2.6 2.6.9-2.6.9-.9 2.6-.9-2.6-2.6-.9 2.6-.9.9-2.6Z"/></svg></div>
      <span class="mk-tag">قريب جداً</span>
      <h3>قسم الأطفال جاي قريب</h3>
      <div class="kd-split">
        <div class="kd-col"><b>ولاد</b><span>قريب جداً</span>
          <a href="https://wa.me/{WA}?text={KIDS_MSG_BOYS}" target="_blank" rel="noopener">اسأل عن ولاد</a></div>
        <div class="kd-col"><b>بنات</b><span>قريب جداً</span>
          <a href="https://wa.me/{WA}?text={KIDS_MSG_GIRLS}" target="_blank" rel="noopener">اسأل عن بنات</a></div>
      </div>
      <p>بنجهز أول تشكيلة أطفال — ولاد وبنات. عايز تعرف أول ما تنزل؟ ابعتلنا على واتساب وإحنا نبلغك.</p>
    </div>"""

# ===== آراء العملاء =====
# بنضيف هنا تقييمات حقيقية بس، والقسم كله مخفي طالما القائمة فاضية.
# كل تقييم: name (الاسم الأول) / stars (1-5) / text (كلام العميل) / product (اختياري)
# مثال:
#   dict(name="منة", stars=5, text="القماش حلو أوي والتوصيل كان سريع", product="فستان كوردروي"),
REVIEWS = []

REV_STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6.1 6.7.9-4.9 4.6 1.2 6.6L12 17.7 6.1 20.8l1.2-6.6L2.4 9.6l6.7-.9L12 2.6Z"/></svg>'

def rev_stars(n):
    return "".join('<i class="%s">%s</i>' % ("on" if i < n else "", REV_STAR) for i in range(5))

def rev_count_txt(n):
    if n == 1:
        return "تقييم واحد من عملاء لوليتا ستور"
    if n == 2:
        return "تقييمين من عملاء لوليتا ستور"
    if 3 <= n <= 10:
        return "%d تقييمات من عملاء لوليتا ستور" % n
    return "%d تقييم من عملاء لوليتا ستور" % n

def rev_num(x):
    t = "%.1f" % x
    return t[:-2] if t.endswith(".0") else t

REV_CARDS = "".join(
    '<figure class="rev"><div class="rstars">%s</div><blockquote>%s</blockquote>'
    '<figcaption><b>%s</b>%s</figcaption></figure>'
    % (rev_stars(int(r.get("stars", 5))), html.escape(r.get("text", "")), html.escape(r.get("name", "")),
       ('<span>%s</span>' % html.escape(r["product"])) if r.get("product") else "")
    for r in REVIEWS)

REV_SECTION = ("""<section class="revs" id="reviews"><div class="wrap">
  <div class="sec-h"><h2>آراء العملاء</h2><p>كلامهم بعد ما استلموا</p></div>
  <div class="rev-sum">
    <div class="rev-big">%s<span>/5</span></div>
    <div><div class="rstars">%s</div><span class="rev-count">%s</span></div>
  </div>
  <div class="grid3">%s</div>
</div></section>

""" % (rev_num(sum(r.get("stars", 5) for r in REVIEWS) / float(len(REVIEWS))),
       rev_stars(int(round(sum(r.get("stars", 5) for r in REVIEWS) / float(len(REVIEWS))))),
       rev_count_txt(len(REVIEWS)), REV_CARDS)) if REVIEWS else ""

# ===== live customer reviews (visitors write their own, shown immediately) =====
# Needs a Supabase project (free tier, no card). Fill both values and rebuild:
#   SB_URL = "https://<project>.supabase.co"
#   SB_KEY = "<anon public key>"   # safe to publish: RLS allows select + insert only
# Setup SQL (run once in the project's SQL editor):
#   create table if not exists reviews (
#     id bigint generated by default as identity primary key,
#     created_at timestamptz not null default now(),
#     name text not null check (char_length(name) between 1 and 20),
#     stars int  not null check (stars between 1 and 5),
#     body text  not null check (char_length(body) between 3 and 300)
#   );
#   alter table reviews enable row level security;
#   create policy "anyone can read"   on reviews for select using (true);
#   create policy "anyone can write"  on reviews for insert with check (true);
#   -- no update or delete policy: the public key can never edit or remove a review
SB_URL = "https://wxacmjhfkadboyadbvkd.supabase.co"
SB_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Ind4YWNtamhma2FkYm95YWRidmtkIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTcwMzAzOTQsImV4cCI6MjExMjYwNjM5NH0.mTtF9kEAP1_jNBj5rUXezhFo3F54B9afgZedGfXOU4k"
REVIEWS_LIVE = bool(SB_URL and SB_KEY)

LIVE_SECTION = ("""<section class="revs" id="reviews"><div class="wrap">
  <div class="sec-h"><h2>آراء العملاء</h2><p>تقييمات حقيقية من اللي اشتروا</p></div>
  <div class="rev-sum" id="rev-sum" style="display:none">
    <div class="rev-big"><span id="rev-avg">0</span><span>/5</span></div>
    <div><div class="rstars" id="rev-avg-stars"></div><span class="rev-count" id="rev-count"></span></div>
  </div>
  <p class="rev-empty" id="rev-empty">لسه مفيش تقييمات — كن أول واحد يقول رأيه.</p>
  <div class="grid3" id="rev-list"></div>
  <div class="rev-form">
    <h3>اكتب تقييمك</h3>
    <div class="stars" id="rv-stars" role="radiogroup" aria-label="التقييم"><button class="st" type="button" data-v="1" aria-label="1 من 5"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6.1 6.7.9-4.9 4.6 1.2 6.6L12 17.7 6.1 20.8l1.2-6.6L2.4 9.6l6.7-.9L12 2.6Z"/></svg></button><button class="st" type="button" data-v="2" aria-label="2 من 5"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6.1 6.7.9-4.9 4.6 1.2 6.6L12 17.7 6.1 20.8l1.2-6.6L2.4 9.6l6.7-.9L12 2.6Z"/></svg></button><button class="st" type="button" data-v="3" aria-label="3 من 5"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6.1 6.7.9-4.9 4.6 1.2 6.6L12 17.7 6.1 20.8l1.2-6.6L2.4 9.6l6.7-.9L12 2.6Z"/></svg></button><button class="st" type="button" data-v="4" aria-label="4 من 5"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6.1 6.7.9-4.9 4.6 1.2 6.6L12 17.7 6.1 20.8l1.2-6.6L2.4 9.6l6.7-.9L12 2.6Z"/></svg></button><button class="st" type="button" data-v="5" aria-label="5 من 5"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6.1 6.7.9-4.9 4.6 1.2 6.6L12 17.7 6.1 20.8l1.2-6.6L2.4 9.6l6.7-.9L12 2.6Z"/></svg></button></div>
    <p class="st-lab" id="rv-lab">دوس على النجوم</p>
    <div class="rate-f">
      <input id="rv-name" maxlength="20" placeholder="اسمك الأول (اختياري)">
      <textarea id="rv-text" maxlength="300" placeholder="اكتب رأيك في القطعة والتجربة (مطلوب)"></textarea>
    </div>
    <button class="cf-btn" id="rv-send" type="button">ابعت التقييم</button>
    <p class="cf-note" id="rv-note"></p>
  </div>
</div></section>

""") if REVIEWS_LIVE else ""

SETTINGS_JS = '\n/* storefront reads store settings + offers from the database so the admin panel controls them */\n(function(){\n  var SB=__SETTINGS_SB__, KEY=__SETTINGS_KEY__;\n  if(!SB||!KEY) return;\n  var H={apikey:KEY,Authorization:\'Bearer \'+KEY};\n  function get(path){ return fetch(SB+\'/rest/v1/\'+path,{headers:H}).then(function(r){ return r.ok?r.json():[]; }).catch(function(){ return []; }); }\n  get(\'store_settings?select=*&id=eq.1\').then(function(rows){\n    var s=(rows&&rows[0])||{};\n    if(s.wa_orders){\n      var links=document.querySelectorAll(\'a[href*="wa.me/"]\');\n      for(var i=0;i<links.length;i++){ links[i].href=links[i].href.replace(/wa\\.me\\/[0-9]+/,\'wa.me/\'+s.wa_orders); }\n    }\n    if(s.vodafone){ var v=document.getElementById(\'vc-num\'); if(v) v.textContent=s.vodafone; }\n    if(s.pay_text){ var e1=document.getElementById(\'pay-p\'); if(e1) e1.textContent=s.pay_text; }\n    if(s.ship_text){ var e2=document.getElementById(\'ship-p\'); if(e2) e2.textContent=s.ship_text; }\n    if(s.exch_text){ var e3=document.getElementById(\'exch-p\'); if(e3) e3.textContent=s.exch_text; }\n    if(s.cover_img){ var hd=document.querySelector(\'header\'); if(hd){ hd.style.backgroundImage=\'linear-gradient(rgba(6,12,30,.74),rgba(6,12,30,.9)),url("\'+s.cover_img+\'")\'; hd.style.backgroundSize=\'cover\'; hd.style.backgroundPosition=\'50% 30%\'; } }\n    if(s.hero_img){ var hi=document.getElementById(\'hero-img\'); if(hi){ hi.src=s.hero_img; hi.hidden=false; var cn=document.querySelector(\'.hero .card-note\'); if(cn) cn.style.display=\'none\'; } }\n  });\n  get(\'store_offers?select=*&id=eq.1\').then(function(rows){\n    var o=(rows&&rows[0])||{}; if(!o.active) return;\n    var t=document.querySelector(\'.off-sheet-ttl\'); if(t&&o.title) t.textContent=o.title;\n    var b=document.querySelector(\'.off-sheet-body\');\n    if(b&&(o.body||o.img)){\n      var html=\'\';\n      if(o.img) html+=\'<img src="\'+o.img+\'" alt="\'+((o.title||\'عروض\')+\' — لوليتا ستور\')+\'" style="width:100%;border-radius:14px;margin-bottom:12px;display:block">\';\n      if(o.body) html+=\'<p style="margin:0;line-height:2;font-size:15px">\'+o.body.replace(/&/g,\'&amp;\').replace(/</g,\'&lt;\')+\'</p>\';\n      b.innerHTML=html;\n    }\n  });\n})();\n'
JS = JS.replace('__SB_URL__', repr(SB_URL)).replace('__SB_KEY__', repr(SB_KEY)).replace('__WA__', WA)
JS = JS + SETTINGS_JS.replace('__SETTINGS_SB__', repr(SB_URL)).replace('__SETTINGS_KEY__', repr(SB_KEY))
CART_JS = '\n/* ---------- cart + checkout ---------- */\n(function(){\n  var SB=__CART_SB__, KEY=__CART_KEY__;\n  if(!SB||!KEY) return;\n  var H={apikey:KEY,Authorization:\'Bearer \'+KEY,\'Content-Type\':\'application/json\'};\n  var WA_DEFAULT=\'201554928877\', VODA_DEFAULT=\'01094721084\', WA=WA_DEFAULT, VODA=VODA_DEFAULT;\n  var cart=[];\n  try{ cart=JSON.parse(localStorage.getItem(\'lolita_cart\')||\'[]\')||[]; }catch(e){ cart=[]; }\n  function save(){ try{ localStorage.setItem(\'lolita_cart\',JSON.stringify(cart)); }catch(e){} }\n  function money(n){ return (Math.round(n*100)/100)+\' جنيه\'; }\n  function esc(t){ return String(t==null?\'\':t).replace(/&/g,\'&amp;\').replace(/</g,\'&lt;\').replace(/>/g,\'&gt;\').replace(/"/g,\'&quot;\'); }\n  function subtotal(){ var t=0; cart.forEach(function(i){ if(i.price) t+=i.price*i.qty; }); return t; }\n  function unknown(){ return cart.some(function(i){ return !i.price; }); }\n\n  /* settings for the numbers */\n  fetch(SB+\'/rest/v1/store_settings?select=wa_orders,vodafone&id=eq.1\',{headers:H}).then(function(r){ return r.ok?r.json():[]; }).then(function(rows){\n    var s=(rows&&rows[0])||{};\n    if(s.wa_orders) WA=s.wa_orders;\n    if(s.vodafone) VODA=s.vodafone;\n  }).catch(function(){});\n\n  /* add-to-cart button on every card */\n  function addButtons(){\n    var cards=document.querySelectorAll(\'.card\');\n    for(var i=0;i<cards.length;i++){\n      var cf=cards[i].querySelector(\'.cf\');\n      if(!cf||cf.querySelector(\'.ct-add\')) continue;\n      var b=document.createElement(\'button\');\n      b.type=\'button\'; b.className=\'ct-add\';\n      b.textContent=\'+ السلة\';\n      b.addEventListener(\'click\',function(ev){\n        var card=ev.target.closest(\'.card\');\n        var sel=card.querySelector(\'.sel b\');\n        var sizes=(card.dataset.sizes||\'\').split(\',\').filter(Boolean);\n        cart.push({\n          name:card.dataset.name||\'\', colour:sel?sel.textContent:\'\', size:sizes[0]||\'\',\n          sizes:sizes, price:card.dataset.price?+card.dataset.price:null, qty:1\n        });\n        save(); render(); openSheet(true);\n      });\n      cf.appendChild(b);\n    }\n  }\n\n  /* bar */\n  var bar=document.createElement(\'div\');\n  bar.id=\'ct-bar\'; bar.hidden=true;\n  bar.innerHTML=\'<span id="ct-bar-n"></span><b id="ct-bar-t"></b>\';\n  document.body.appendChild(bar);\n  bar.addEventListener(\'click\',function(){ openSheet(true); });\n\n  /* sheet */\n  var sh=document.createElement(\'div\');\n  sh.id=\'ct-sheet\'; sh.hidden=true;\n  sh.innerHTML=\'<div id="ct-bd"></div><div id="ct-in">\'\n    +\'<div id="ct-top"><b>سلة الطلب</b><button type="button" id="ct-x">إغلاق</button></div>\'\n    +\'<div id="ct-body">\'\n    +\'<div id="ct-list"></div>\'\n    +\'<div id="ct-form">\'\n    +\'<label>الاسم<input id="ct-name" type="text" autocomplete="name"></label>\'\n    +\'<label>الموبايل<input id="ct-phone" type="tel" inputmode="numeric" autocomplete="tel" placeholder="01xxxxxxxxx"></label>\'\n    +\'<label>العنوان بالتفصيل<input id="ct-addr" type="text" placeholder="المحافظة، المدينة، الشارع، رقم العمارة"></label>\'\n    +\'<label>طريقة الدفع<select id="ct-pay"><option value="cod">الدفع عند الاستلام</option><option value="vodafone_cash">فودافون كاش</option></select></label>\'\n    +\'<label>ملاحظة (اختياري)<input id="ct-note" type="text"></label>\'\n    +\'<label>كود خصم (اختياري)<div id="ct-coderow"><input id="ct-code" type="text"><button type="button" id="ct-apply">تطبيق</button></div></label>\'\n    +\'<div id="ct-msg"></div>\'\n    +\'<div id="ct-sum"><span>الإجمالي</span><b id="ct-total">0 جنيه</b></div>\'\n    +\'<button type="button" id="ct-send">أكّد الطلب</button>\'\n    +\'</div>\'\n    +\'<div id="ct-done" hidden></div>\'\n    +\'</div></div>\';\n  document.body.appendChild(sh);\n  document.getElementById(\'ct-x\').addEventListener(\'click\',function(){ openSheet(false); });\n  document.getElementById(\'ct-bd\').addEventListener(\'click\',function(){ openSheet(false); });\n\n  function openSheet(on){ sh.hidden=!on; if(on) render(); }\n  function render(){\n    var n=cart.reduce(function(a,i){return a+i.qty;},0);\n    bar.hidden=(n===0);\n    document.getElementById(\'ct-bar-n\').textContent=\'السلة (\'+n+\')\';\n    document.getElementById(\'ct-bar-t\').textContent=unknown()?\'\':\' — \'+money(subtotal());\n    var L=document.getElementById(\'ct-list\'); if(!L) return;\n    if(!cart.length){ L.innerHTML=\'<div class="ct-empty">السلة فاضية.</div>\'; }\n    else{\n      L.innerHTML=cart.map(function(it,idx){\n        var sz=\'\';\n        if(it.sizes&&it.sizes.length){\n          sz=\'<select data-ctsz="\'+idx+\'">\'+it.sizes.map(function(s){return \'<option\'+(s===it.size?\' selected\':\'\')+\'>\'+esc(s)+\'</option>\';}).join(\'\')+\'</select>\';\n        }\n        return \'<div class="ct-item">\'\n          +\'<div class="ct-i1"><b>\'+esc(it.name)+\'</b><span>\'+esc(it.colour||\'\')+(sz?\' · مقاس \'+sz:\'\')+\'</span></div>\'\n          +\'<div class="ct-i2">\'\n          +\'<button type="button" data-ctm="\'+idx+\'">−</button><b>\'+it.qty+\'</b><button type="button" data-ctp="\'+idx+\'">+</button>\'\n          +\'<span class="ct-pr">\'+(it.price?money(it.price*it.qty):\'السعر على واتساب\')+\'</span>\'\n          +\'<button type="button" class="ct-del" data-ctd="\'+idx+\'">حذف</button>\'\n          +\'</div></div>\';\n      }).join(\'\');\n    }\n    var tot=document.getElementById(\'ct-total\');\n    if(tot){ var base0=Math.max(0,subtotal()-(window.__ctDisc||0)); tot.textContent=(subtotal()===0)?\'السعر على واتساب\':(money(base0)+(unknown()?\' + قطع بالسعر على واتساب\':\'\')); }\n  }\n  document.getElementById(\'ct-list\').addEventListener(\'click\',function(e){\n    var b=e.target.closest(\'button\'); if(!b) return;\n    var i=+(b.dataset.ctm||b.dataset.ctp||b.dataset.ctd||-1); if(i<0) return;\n    if(b.dataset.ctp) cart[i].qty++;\n    if(b.dataset.ctm){ cart[i].qty--; if(cart[i].qty<1) cart.splice(i,1); }\n    if(b.dataset.ctd) cart.splice(i,1);\n    save(); render();\n  });\n  document.getElementById(\'ct-list\').addEventListener(\'change\',function(e){\n    var s=e.target.closest(\'[data-ctsz]\'); if(!s) return;\n    cart[+s.dataset.ctsz].size=s.value; save();\n  });\n\n  /* discount */\n  document.getElementById(\'ct-apply\').addEventListener(\'click\',function(){\n    var code=(document.getElementById(\'ct-code\').value||\'\').trim();\n    var msg=document.getElementById(\'ct-msg\');\n    if(!code){ msg.textContent=\'اكتب الكود الأول.\'; return; }\n    fetch(SB+\'/rest/v1/rpc/check_discount\',{method:\'POST\',headers:H,body:JSON.stringify({p_code:code})})\n      .then(function(r){ return r.json(); })\n      .then(function(d){\n        if(!d||!d.ok){ msg.textContent=(d&&d.reason===\'expired\')?\'الكود ده انتهت مدته.\':((d&&d.reason===\'used\')?\'الكود ده خلص عدد مراته.\':\'الكود مش صحيح.\'); window.__ctDisc=0; render(); return; }\n        var base=subtotal();\n        var disc=(d.kind===\'percent\')?(base*d.value/100):d.value;\n        window.__ctDisc=Math.min(disc,base); window.__ctCode=d.code;\n        msg.textContent=\'الخصم اتطبق: \'+money(window.__ctDisc);\n        render();\n      }).catch(function(){ msg.textContent=\'مش قادر أتحقق من الكود دلوقتي.\'; });\n  });\n\n  /* submit */\n  document.getElementById(\'ct-send\').addEventListener(\'click\',function(){\n    var msg=document.getElementById(\'ct-msg\'), btn=this;\n    var name=(document.getElementById(\'ct-name\').value||\'\').trim();\n    var phone=(document.getElementById(\'ct-phone\').value||\'\').replace(/\\D/g,\'\');\n    var addr=(document.getElementById(\'ct-addr\').value||\'\').trim();\n    var pay=document.getElementById(\'ct-pay\').value;\n    var note=(document.getElementById(\'ct-note\').value||\'\').trim();\n    if(!cart.length){ msg.textContent=\'السلة فاضية.\'; return; }\n    if(!name){ msg.textContent=\'اكتب اسمك.\'; return; }\n    if(!/^01[0-9]{9}$/.test(phone)){ msg.textContent=\'رقم الموبايل مش مظبوط — اكتبه 11 رقم زي 01012345678.\'; return; }\n    if(addr.length<8){ msg.textContent=\'اكتب العنوان بالتفصيل عشان الشحن.\'; return; }\n    msg.textContent=\'بنبعت الطلب…\'; btn.disabled=true;\n    var total=Math.max(0,subtotal()-(window.__ctDisc||0));\n    var items=cart.map(function(i){ return {name:i.name,colour:i.colour,size:i.size,qty:i.qty,price:i.price}; });\n    var payload={customer_name:name,phone:phone,address:addr,items:items,payment:pay,note:(note+(window.__ctCode?(\' | كود خصم: \'+window.__ctCode):\'\')).trim()||null,subtotal:total,status:\'new\'};\n    fetch(SB+\'/rest/v1/orders\',{method:\'POST\',headers:{apikey:KEY,Authorization:\'Bearer \'+KEY,\'Content-Type\':\'application/json\',Prefer:\'return=minimal\'},body:JSON.stringify(payload)})\n      .then(function(r){\n        btn.disabled=false;\n        if(!r.ok) throw new Error(\'send failed\');\n        cart=[]; save(); window.__ctDisc=0; window.__ctCode=null;\n        var lines=\'طلب جديد من الموقع:%0A\'+items.map(function(i){ return \'• \'+i.name+(i.colour?(\' — \'+i.colour):\'\')+(i.size?(\' — مقاس \'+i.size):\'\')+\' × \'+i.qty; }).join(\'%0A\')\n          +\'%0A%0Aالاسم: \'+encodeURIComponent(name)+\'%0Aالموبايل: \'+phone+\'%0Aالعنوان: \'+encodeURIComponent(addr)\n          +\'%0Aالدفع: \'+encodeURIComponent(pay===\'cod\'?\'الدفع عند الاستلام\':\'فودافون كاش\')\n          +((total>0)?(\'%0Aالإجمالي: \'+total+\' جنيه\'):\'%0Aالسعر على واتساب\')+(unknown()&&total>0?\' + قطع بالسعر على واتساب\':\'\');\n        var done=document.getElementById(\'ct-done\');\n        document.getElementById(\'ct-form\').hidden=true;\n        done.hidden=false;\n        done.innerHTML=\'<div class="ct-ok"><b>تم استلام طلبك ✓</b><p>هنكلمك على \'+phone+\' نأكد المقاس والتوصيل.</p></div>\'\n          +\'<div class="ct-sum2">\'+items.map(function(i){return \'<div>\'+esc(i.name)+\' × \'+i.qty+\'</div>\';}).join(\'\')+\'<b>\'+((total>0)?(\'الإجمالي: \'+total+\' جنيه\'):\'السعر على واتساب\')+\'</b></div>\'\n          +(pay===\'vodafone_cash\'\n            ? \'<div class="ct-voda"><b>تحويل فودافون كاش</b><p>حوّل \'+((total>0)?(total+\' جنيه\'):\'إجمالي الطلب\')+\' على <span class="ct-num">\'+VODA+\'</span>، وبعدين ابعتلنا صورة التحويل على واتساب.</p>\'\n              +\'<a class="ct-wa2" href="https://wa.me/\'+WA+\'?text=\'+encodeURIComponent(\'بعتلك صورة تحويل فودافون كاش لطلب \'+name+\' بإجمالي الطلب\')+\'" target="_blank" rel="noopener">ابعت صورة التحويل على واتساب</a></div>\'\n            : \'\')\n          +\'<a class="ct-wa" href="https://wa.me/\'+WA+\'?text=\'+lines+\'" target="_blank" rel="noopener">ابعت الطلب على واتساب كمان</a>\'\n          +\'<button type="button" id="ct-close2">تمام</button>\';\n        document.getElementById(\'ct-close2\').addEventListener(\'click\',function(){ openSheet(false); location.reload(); });\n      })\n      .catch(function(){ btn.disabled=false; msg.textContent=\'مش قادر أبعت الطلب — جرّب تاني أو ابعتلنا على واتساب.\'; });\n  });\n\n  var css=document.createElement(\'style\');\n  css.textContent=\'\'\n   +\'.ct-add{margin-inline-start:8px;border:1px solid rgba(231,201,106,.7);background:transparent;color:#E7C96A;border-radius:10px;padding:7px 10px;font:inherit;font-size:12.5px;font-weight:700;cursor:pointer}\'\n   +\'#ct-bar{position:fixed;left:50%;transform:translateX(-50%);bottom:16px;z-index:60;display:flex;gap:8px;align-items:center;background:#0B1533;color:#fff;border:1px solid rgba(231,201,106,.6);border-radius:999px;padding:11px 18px;font-family:Cairo,sans-serif;font-size:14px;box-shadow:0 12px 30px rgba(0,0,0,.35);cursor:pointer}\'\n   +\'#ct-bar b{color:#E7C96A}\'\n   +\'#ct-sheet{position:fixed;inset:0;z-index:80;font-family:Cairo,sans-serif}\'\n   +\'#ct-bd{position:absolute;inset:0;background:rgba(5,10,24,.6)}\'\n   +\'#ct-in{position:absolute;inset-inline:0;bottom:0;max-height:92vh;overflow:auto;background:#FBF8F2;border-radius:20px 20px 0 0;padding:14px 14px 24px}\'\n   +\'#ct-top{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}\'\n   +\'#ct-top b{font-size:17px}\'\n   +\'#ct-x{border:1px solid #E3DCCB;background:#fff;border-radius:9px;padding:8px 12px;font:inherit;font-size:13px;cursor:pointer}\'\n   +\'#ct-form label{display:block;font-size:13px;font-weight:700;margin:10px 0 4px;color:#0B1533}\'\n   +\'#ct-form input,#ct-form select{width:100%;border:1px solid #E3DCCB;border-radius:11px;padding:12px;font:inherit;font-size:15px;background:#fff}\'\n   +\'#ct-coderow{display:flex;gap:8px}#ct-coderow input{flex:1}#ct-coderow button{border:0;border-radius:11px;padding:0 14px;background:#0B1533;color:#fff;font:inherit;font-size:13px;cursor:pointer}\'\n   +\'.ct-item{border:1px solid #E3DCCB;background:#fff;border-radius:12px;padding:10px;margin-bottom:8px}\'\n   +\'.ct-i1 b{display:block;font-size:14px}.ct-i1 span{font-size:12.5px;color:#6B7280}\'\n   +\'.ct-i2{display:flex;align-items:center;gap:8px;margin-top:8px;flex-wrap:wrap}\'\n   +\'.ct-i2 button{width:34px;height:34px;border-radius:9px;border:1px solid #E3DCCB;background:#fff;font:inherit;font-size:16px;cursor:pointer}\'\n   +\'.ct-pr{margin-inline-start:auto;font-weight:800;font-size:13px}\'\n   +\'.ct-del{border-color:#F0C6C0!important;color:#B42318;width:auto!important;padding:0 10px;font-size:12.5px!important}\'\n   +\'#ct-sum{display:flex;justify-content:space-between;align-items:center;margin:14px 0;font-size:15px}#ct-sum b{font-size:19px;color:#0B1533}\'\n   +\'#ct-send{width:100%;border:0;border-radius:13px;padding:15px;background:linear-gradient(180deg,#E7C96A,#D8B24A);color:#0B1533;font:inherit;font-size:16px;font-weight:800;cursor:pointer}\'\n   +\'#ct-msg{font-size:13px;color:#B42318;margin-top:8px;min-height:18px}\'\n   +\'.ct-ok{background:#EAF7EF;border:1px solid #B7E3C6;border-radius:14px;padding:14px;margin-bottom:12px}\'\n   +\'.ct-ok b{display:block;font-size:17px;color:#1E7A4C;margin-bottom:6px}\'\n   +\'.ct-sum2{background:#fff;border:1px solid #E3DCCB;border-radius:14px;padding:12px;font-size:14px;line-height:1.9;margin-bottom:12px}\'\n   +\'.ct-voda{background:#FFF6E5;border:1px solid #F0D9A8;border-radius:14px;padding:14px;margin-bottom:12px}\'\n   +\'.ct-voda b{display:block;font-size:16px;margin-bottom:6px}.ct-voda p{margin:0 0 10px;font-size:13.5px;line-height:1.9}\'\n   +\'.ct-num{font-weight:800;font-size:16px;letter-spacing:.5px;color:#0B1533}\'\n   +\'.ct-wa2,.ct-wa{display:block;text-align:center;border-radius:12px;padding:13px;font-size:14.5px;font-weight:800;text-decoration:none;margin-bottom:10px}\'\n   +\'.ct-wa2{background:#1E7A4C;color:#fff}.ct-wa{background:#0B1533;color:#fff}\'\n   +\'#ct-close2{width:100%;border:1px solid #E3DCCB;background:#fff;border-radius:12px;padding:13px;font:inherit;font-size:14px;cursor:pointer}\'\n   +\'.ct-empty{font-size:14px;color:#6B7280;padding:14px 0}\'\n   +\'@media(min-width:760px){#ct-in{inset-inline:auto;left:50%;transform:translateX(-50%);width:460px;border-radius:20px;bottom:4vh;max-height:88vh}}\';\n  document.head.appendChild(css);\n\n  function boot(){ addButtons(); render(); }\n  if(document.readyState===\'loading\') document.addEventListener(\'DOMContentLoaded\',boot); else boot();\n  setInterval(addButtons,2500);\n})();\n'
JS = JS + CART_JS.replace('__CART_SB__', repr(SB_URL)).replace('__CART_KEY__', repr(SB_KEY))
CATS_JS = '\n/* section chips come from the store_cats table so the admin panel controls name, order and visibility */\n(function(){\n  var SB=__CATS_SB__, KEY=__CATS_KEY__;\n  if(!SB||!KEY) return;\n  fetch(SB+\'/rest/v1/store_cats?select=key,label,position,hidden&order=position.asc\',{headers:{apikey:KEY,Authorization:\'Bearer \'+KEY}})\n    .then(function(r){ return r.ok?r.json():[]; })\n    .then(function(rows){\n      if(!rows||!rows.length) return;\n      var any=document.querySelector(\'.chip[data-f]\');\n      if(!any) return;\n      var bar=any.parentNode;\n      var go=bar.querySelector(\'.chip.go\');\n      var hidden={};\n      rows.forEach(function(c){\n        var chip=bar.querySelector(\'.chip[data-f="\'+c.key+\'"]\');\n        if(chip){\n          var tag=chip.querySelector(\'span\');\n          chip.innerHTML=(c.label||c.key)+(tag?(\' \'+tag.outerHTML):\'\');\n          chip.style.display=c.hidden?\'none\':\'\';\n          bar.insertBefore(chip,go||null);\n        }\n        if(c.hidden) hidden[c.key]=1;\n      });\n      if(go) bar.appendChild(go);\n      var keys=Object.keys(hidden);\n      if(keys.length){\n        var hide=function(){\n          for(var i=0;i<keys.length;i++){\n            var cards=document.querySelectorAll(\'.card[data-cat="\'+keys[i]+\'"]\');\n            for(var j=0;j<cards.length;j++){ if(cards[j].style.display!==\'none\') cards[j].style.display=\'none\'; }\n          }\n        };\n        hide();\n        var grid=document.getElementById(\'grid\');\n        if(grid&&window.MutationObserver){ new MutationObserver(hide).observe(grid,{childList:true}); }\n        setInterval(hide,3000);\n      }\n    })\n    .catch(function(){});\n})();\n'
JS = JS + CATS_JS.replace('__CATS_SB__', repr(SB_URL)).replace('__CATS_KEY__', repr(SB_KEY))



# ===== عروض =====
# عرض واحد = dict واحد في القائمة. سيب القائمة فاضية = مفيش عروض على الموقع خالص.
# active=False بيطفي العرض من غير ما تشيله.
# مثال:
#   dict(title="عرض الشتاء", line="خصم 20% على كل الفساتين", detail="ينفع على الفساتين والأطقم، ومش مع عرض تاني", until="لحد آخر الشهر", active=True),
OFFERS = []
ACTIVE_OFFERS = [o for o in OFFERS if o.get("active", True)]

def offer_wa(o):
    msg = "أهلاً لوليتا ستور، عايز أستفيد من العرض: %s — %s." % (o.get("title", ""), o.get("line", ""))
    return "https://wa.me/%s?text=%s" % (WA, urllib.parse.quote(msg))

OFFER_BAR = ""
OFFER_ASK = urllib.parse.quote("أهلاً لوليتا ستور، عايز أعرف عن العروض الحالية.")
OFFERS_EMPTY = (
    '<section class="offers" id="offers"><div class="wrap">'
    '<div class="sec-h"><h2>العروض</h2><p>قريب</p></div>'
    '<div class="mk-empty" style="display:block">'
    '<div class="mk-ico"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.6 12.6l-8-8A2 2 0 0 0 11.2 4H6a2 2 0 0 0-2 2v5.2a2 2 0 0 0 .6 1.4l8 8a2 2 0 0 0 2.8 0l5.2-5.2a2 2 0 0 0 0-2.8ZM8.5 9A1.5 1.5 0 1 1 10 7.5 1.5 1.5 0 0 1 8.5 9Z"/></svg></div>'
    '<span class="mk-tag">قريب</span>'
    '<h3>عروض لوليتا ستور جاية قريب</h3>'
    '<p>بنجهز عروض وخصومات على الفساتين والأطقم والمكياج. عايز تعرف أول ما العرض ينزل؟ اسألنا على واتساب وإحنا نقولك المتاح دلوقتي.</p>'
    '<button class="off-cta" id="off-ask" type="button" data-wa="https://wa.me/{WA}?text={OFFER_ASK}">'
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.6-6.1c-.3-.1-1.6-.8-1.8-.9s-.4-.1-.6.1-.7.9-.9 1.1-.4.2-.7.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.6-1.2.1-.2 0-.4 0-.5s-.6-1.5-.9-2-.5-.4-.6-.4h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.1 4.5c1.9.7 2.3.6 2.7.6a3 3 0 0 0 2-1.4 2.4 2.4 0 0 0 .2-1.4c-.1-.1-.3-.2-.6-.3Z"/></svg>'
    'اسأل عن العروض على واتساب</button></div></div></section>\n').replace('{WA}', WA).replace('{OFFER_ASK}', OFFER_ASK)

NAV_OFFERS = ""
OFFERS_NEW = ""
if ACTIVE_OFFERS:
    OFFERS_NEW = '<span class="new" aria-hidden="true">جديد</span>'
    NAV_OFFERS = ('<button class="nav-off" type="button" data-offers-open aria-haspopup="dialog" aria-controls="off-sheet" aria-label="العروض — عرض متاح دلوقتي">'
                  '<span class="nav-dot" aria-hidden="true"></span>العروض'
                  '<span class="nav-badge">جديد</span></button>')

OFFERS_SECTION = ""
if ACTIVE_OFFERS:
    o0 = ACTIVE_OFFERS[0]
    OFFER_BAR = (
        '<div class="obar" id="obar"><div class="wrap">'
        '<span class="ob-txt"><b>%s</b> — %s</span>'
        '<button class="ob-cta" type="button" data-offers-open aria-haspopup="dialog">شوف العرض</button>'
        '<button class="ob-x" id="ob-x" type="button" aria-label="إغلاق">&times;</button>'
        '</div></div>'
        '<script>(function(){try{if(localStorage.getItem("obar:%s")==="1"){var b=document.getElementById("obar");if(b)b.style.display="none";}}catch(e){}})();</script>'
        % (html.escape(o0.get("title", "")), html.escape(o0.get("line", "")), html.escape(o0.get("title", ""))[:40])
    )
    _cards = ""
    for o in ACTIVE_OFFERS:
        _cards += (
            '<div class="off"><span class="off-tag">عرض</span><h3>%s</h3>'
            '<div class="off-line">%s</div>%s%s'
            '<a class="off-btn" href="%s" target="_blank" rel="noopener">'
            '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.6-6.1c-.3-.1-1.6-.8-1.8-.9s-.4-.1-.6.1-.7.9-.9 1.1-.4.2-.7.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.6-1.2.1-.2 0-.4 0-.5s-.6-1.5-.9-2-.5-.4-.6-.4h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.1 4.5c1.9.7 2.3.6 2.7.6a3 3 0 0 0 2-1.4 2.4 2.4 0 0 0 .2-1.4c-.1-.1-.3-.2-.6-.3Z"/></svg>'
            'اطلب العرض على واتساب</a></div>'
            % (html.escape(o.get("title", "")), html.escape(o.get("line", "")),
               ('<p>%s</p>' % html.escape(o["detail"])) if o.get("detail") else "",
               ('<span class="off-until">%s</span>' % html.escape(o["until"])) if o.get("until") else "",
               offer_wa(o))
        )
    OFFERS_SECTION = (
        '<section class="offers" id="offers"><div class="wrap">'
        '<div class="sec-h"><h2>عروض شغالة</h2><p>%d عرض</p></div>'
        '<div class="grid-off">%s</div></div></section>\n' % (len(ACTIVE_OFFERS), _cards)
    )

if not OFFERS_SECTION:
    OFFERS_SECTION = OFFERS_EMPTY

# العروض مش بتظهر في الصفحة: بتفتح كـ overlay من زرار العروض العايم.
OFFERS_SHEET = (
    '<div class="off-sheet" id="off-sheet" role="dialog" aria-modal="true" aria-label="العروض" hidden>'
    '<div class="off-sheet-bd" id="off-sheet-bd"></div>'
    '<div class="off-sheet-in">'
    '<div class="off-sheet-top"><span class="off-grab" aria-hidden="true"></span><b class="off-sheet-ttl">العروض</b>'
    '<button class="off-sheet-x" id="off-sheet-x" type="button" aria-label="إغلاق العروض">'
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.2 4.8 12 10.6l5.8-5.8 1.4 1.4L13.4 12l5.8 5.8-1.4 1.4L12 13.4l-5.8 5.8-1.4-1.4L10.6 12 4.8 6.2Z"/></svg>'
    '</button></div>'
    '<div class="off-sheet-body">%s</div>'
    '</div></div>\n' % OFFERS_SECTION
)

JSONLD = '<script type="application/ld+json">' + '{"@context": "https://schema.org", "@type": "Store", "name": "لوليتا ستور", "alternateName": "Lolita Store", "url": "https://lolita.surge.sh/", "description": "لوليتا ستور: فساتين وأطقم وكارديجان وملابس أطفال بمقاسات وألوان متعددة، الطلب على واتساب والدفع فودافون كاش أو عند الاستلام.", "telephone": "+201554928877", "contactPoint": {"@type": "ContactPoint", "telephone": "+201554928877", "contactType": "sales", "areaServed": "EG", "availableLanguage": ["ar"]}, "areaServed": {"@type": "Country", "name": "Egypt"}, "currenciesAccepted": "EGP", "paymentAccepted": "Vodafone Cash, Cash on delivery", "address": {"@type": "PostalAddress", "addressCountry": "EG"}}' + '</script>\n'
page = f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>لوليتا ستور | فساتين وأطقم وكارديجان وملابس أطفال — اطلب على واتساب</title>
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='%230B1533'/><text x='32' y='46' font-size='38' font-family='serif' fill='%23E7C96A' text-anchor='middle'>L</text></svg>">
<meta name="description" content="لوليتا ستور — فساتين وأطقم وكارديجان وسويت شيرتات وملابس أطفال بمقاسات وألوان متعددة. اختار القطعة واللون وابعت طلبك على واتساب، والدفع فودافون كاش أو عند الاستلام، والشحن لكل محافظات مصر.">
<link rel="canonical" href="https://lolita.surge.sh/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="لوليتا ستور">
<meta property="og:title" content="لوليتا ستور | فساتين وأطقم وملابس أطفال — اطلب على واتساب">
<meta property="og:description" content="تشكيلة فساتين وأطقم وكارديجان وملابس أطفال، اختار اللون والمقاس وابعت طلبك على واتساب.">
<meta property="og:url" content="https://lolita.surge.sh/">
<meta property="og:locale" content="ar_EG">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&family=El+Messiri:wght@500;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
{JSONLD}</head>
<body>

{OFFER_BAR}
<div class="strip"><div class="wrap">
  <span>أهلاً بيك في <b>لوليتا ستور</b> — تشكيلة الشتاء وصلت</span>
  <span class="hide-s">واتساب: <b class="tel">+20 155 492 8877</b></span>
</div></div>

<header>
  <div class="wrap hd">
    <div class="brand">
      <div class="mark">L</div>
      <div class="bn"><b>لوليتا ستور</b><span>Lolita Store</span></div>
    </div>
    {NAV_OFFERS}
    <a class="cta" href="https://wa.me/{WA}" target="_blank" rel="noopener">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.6-6.1c-.3-.1-1.6-.8-1.8-.9s-.4-.1-.6.1-.7.9-.9 1.1-.4.2-.7.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.6-1.2.1-.2 0-.4 0-.5s-.6-1.5-.9-2-.5-.4-.6-.4h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.1 4.5c1.9.7 2.3.6 2.7.6a3 3 0 0 0 2-1.4 2.4 2.4 0 0 0 .2-1.4c-.1-.1-.3-.2-.6-.3Z"/></svg>
      <span>كلمنا واتساب</span>
    </a>
  </div>
  <div class="wrap hero">
    <div>
      <p class="eyebrow">تشكيلة الشتاء</p>
      <h1>لبس شيك<br><em>على قدّك</em></h1>
      <p>فساتين وأطقم وكارديجان، كل قطعة بألوانها. اختار اللون اللي يعجبك وابعتلنا على واتساب، وإحنا نكمل معاك المقاس والسعر.</p>
      <div class="stats">
        <div class="stat"><b>{len(P)}</b><span>موديل</span></div>
        <div class="stat"><b>{total_colours}</b><span>لون</span></div>
        <div class="stat"><b>{len([c for c in CATS if c[0]!='all'])}</b><span>أقسام</span></div>
      </div>
    </div>
    <div class="card-note">
      <b>كل قطعة ليها ألوانها</b>
      دوس على اللون تشوف القطعة بيه، وبعدها ابعت طلبك على واتساب في رسالة جاهزة.
    </div>
    <img id="hero-img" alt="لوليتا ستور — تشكيلة الشتاء" hidden style="width:100%;max-height:340px;object-fit:cover;border-radius:18px;margin-top:14px">
  </div>
</header>

{OFFERS_SHEET}
<div class="chips"><div class="wrap">{chips}</div></div>

<section class="sec"><div class="wrap">
  <div class="sec-h">
    <h2>المنتجات</h2>
    <p id="sec-count">{len(P)} موديل — {total_colours} لون</p>
  </div>
  <div class="subf" id="subf" role="group" aria-label="أطفال ولاد ولا بنات">
    <button class="sfb is-on" data-s="all" type="button">كل الأطفال</button>
    <button class="sfb" data-s="boys" type="button">ولاد</button>
    <button class="sfb" data-s="girls" type="button">بنات</button>
  </div>
  <div class="grid" id="grid">{cards}
{KD_BLOCK}
{MK_BLOCK}
    <div class="cta-card" id="cta-card">
      <h3>\u0645\u0634 \u0644\u0627\u0642\u064a \u0627\u0644\u0644\u064a \u0641\u064a \u062f\u0645\u0627\u063a\u0643\uff1f</h3>
      <p>\u0627\u0648\u0635\u0641\u0644\u0646\u0627 \u0627\u0644\u0645\u0648\u062f\u064a\u0644 \u0628\u0643\u0644\u0627\u0645\u0643 \u0641\u064a \u0642\u0633\u0645 \u0627\u0644\u064a\u0648\u0632\u064a\u0631\u060c \u0648\u0627\u062d\u0646\u0627 \u0646\u0631\u062f \u0639\u0644\u064a\u0643 \u0628\u0627\u0644\u0633\u0639\u0631 \u0648\u0627\u0644\u0645\u062a\u0627\u062d.</p>
      <a href="#custom">\u270e \u0627\u0643\u062a\u0628 \u0637\u0644\u0628\u0643</a>
    </div>
  </div>
</div></section>

<section class="custom" id="custom"><div class="wrap"><div class="in">
  <div class="copy">
    <p class="eyebrow2">قسم اليوزير</p>
    <h2>اطلب على مزاجك<br>في 4 اختيارات</h2>
    <p>اختار نوع القطعة والمقاس واللون والميزانية، واكتب أي حاجة تانية في الملاحظات. الرسالة بتوصلنا على واتساب جاهزة، وإحنا نرد عليك بالسعر والمتاح والمدة.</p>
    <ul>
      <li>اختيارات جاهزة بدل الكتابة الطويلة</li>
      <li>نقولك السعر والمدة قبل ما نبدأ</li>
      <li>من غير أي التزام — مجرد طلب</li>
    </ul>
  </div>
  <form class="cform" id="cf" action="#" novalidate>
    <div class="fld full">
      <label>نوع القطعة</label>
      <div class="pick">{type_chips}</div>
    </div>
    <div class="fld full">
      <label>المقاس <i>(اختياري)</i></label>
      <div class="pick">{size_chips}</div>
    </div>
    <div class="fld full">
      <label>اللون <i>(اختياري)</i></label>
      <div class="pick">{colour_chips}</div>
    </div>
    <div class="fld full">
      <label>الميزانية <i>(اختياري)</i></label>
      <div class="pick">{budget_chips}</div>
    </div>
    <div class="fld full">
      <label for="cf-note-in">أي حاجة تانية <i>(اختياري)</i></label>
      <textarea id="cf-note-in" placeholder="مثال: عايزة الذيل واسع شوية، أو القماش يكون ستان…"></textarea>
    </div>
    <div class="cf-prev"><b>الرسالة اللي هتوصلنا</b><span id="cf-prev"></span></div>
    <a class="cf-btn" id="cf-send" href="https://wa.me/{WA}" target="_blank" rel="noopener">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.6-6.1c-.3-.1-1.6-.8-1.8-.9s-.4-.1-.6.1-.7.9-.9 1.1-.4.2-.7.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.6-1.2.1-.2 0-.4 0-.5s-.6-1.5-.9-2-.5-.4-.6-.4h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.1 4.5c1.9.7 2.3.6 2.7.6a3 3 0 0 0 2-1.4 2.4 2.4 0 0 0 .2-1.4c-.1-.1-.3-.2-.6-.3Z"/></svg>
      ابعت طلبك على واتساب
    </a>
    <p class="cf-note" id="cf-note"></p>
  </form>
</div></div></section>

<section class="how"><div class="wrap">
  <h2>إزاي تطلب؟</h2>
  <div class="steps">
    <div class="step"><i>1</i><b>اختار القطعة واللون</b><span>دوس على اللون اللي يعجبك في أي موديل، وشوف القطعة بيه.</span></div>
    <div class="step"><i>2</i><b>ابعت الطلب على واتساب</b><span>زرار واتساب بيفتحلك رسالة جاهزة فيها اسم القطعة واللون.</span></div>
    <div class="step"><i>3</i><b>نكمل معاك المقاس والسعر</b><span>اكتبلنا مقاسك، وإحنا نأكدلك السعر والتوصيل.</span></div>
  </div>
</div></section>

<section class="info" id="info"><div class="wrap">
  <div class="sec-h"><h2>الدفع والشحن والاستبدال</h2><p>كل حاجة واضحة من الأول</p></div>
  <div class="grid3">
    <div class="icard">
      <span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2Zm0 4H4V6h16Zm0 10H4v-6h16Z"/></svg></span>
      <h3>الدفع</h3>
      <p id="pay-p">فودافون كاش على الرقم</p>
      <div class="pay-num"><span class="num" id="vc-num">01094721084</span>
        <button class="copy-btn" id="vc-copy" type="button" aria-label="انسخ رقم فودافون كاش">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 1H4a2 2 0 0 0-2 2v14h2V3h12Zm3 4H8a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2Zm0 16H8V7h11Z"/></svg>
          <span id="vc-copy-t">انسخ</span>
        </button>
      </div>
      <p>بعد التحويل ابعتلنا صورة التحويل على واتساب <b>01554928877</b>.</p>
    </div>
    <div class="icard">
      <span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h11v9H3Zm12 3h3.5L21 12v3h-6ZM6.5 20a2 2 0 1 1 0-4 2 2 0 0 1 0 4Zm11 0a2 2 0 1 1 0-4 2 2 0 0 1 0 4Z"/></svg></span>
      <h3>الشحن</h3>
      <p id="ship-p">الشحن عن طريق شركة شحن، وعلى حساب العميل، والمدة على حسب شركة الشحن.</p>
    </div>
    <div class="icard">
      <span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5V2L7 6l5 4V7a5 5 0 1 1-5 5H5a7 7 0 1 0 7-7Z"/></svg></span>
      <h3>الاستبدال</h3>
      <p id="exch-p">الاستبدال خلال <b>5 أيام</b>.</p>
      <p>كلّمنا على واتساب وإحنا نظبط معاك الاستبدال.</p>
    </div>
  </div>
  <p class="note">الطلبات والاستفسارات على واتساب <b>01554928877</b> — والدفع فودافون كاش على <b>01094721084</b>.</p>
</div></section>

<div class="wrap band"><div class="in">
  <div>
    <h3>عندك سؤال عن مقاس أو لون؟</h3>
    <p>ابعتلنا على واتساب وإحنا نرد عليك ونقولك المتاح.</p>
  </div>
  <a href="https://wa.me/{WA}" target="_blank" rel="noopener">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.6-6.1c-.3-.1-1.6-.8-1.8-.9s-.4-.1-.6.1-.7.9-.9 1.1-.4.2-.7.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.6-1.2.1-.2 0-.4 0-.5s-.6-1.5-.9-2-.5-.4-.6-.4h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.1 4.5c1.9.7 2.3.6 2.7.6a3 3 0 0 0 2-1.4 2.4 2.4 0 0 0 .2-1.4c-.1-.1-.3-.2-.6-.3Z"/></svg>
    كلمنا على واتساب
  </a>
</div></div>

{REV_SECTION}{LIVE_SECTION}
<footer><div class="wrap">
  <div>
    <b>لوليتا ستور</b>
    <small>الأسعار والتوصيل والمقاسات على واتساب</small>
  </div>
  <div style="text-align:end">
    <span class="tel">+20 155 492 8877</span>
    <small>ابعتلنا رسالة على واتساب</small>
  </div>
</div></footer>

<a class="fab" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="واتساب">
  <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.6-6.1c-.3-.1-1.6-.8-1.8-.9s-.4-.1-.6.1-.7.9-.9 1.1-.4.2-.7.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.6-1.2.1-.2 0-.4 0-.5s-.6-1.5-.9-2-.5-.4-.6-.4h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.1 4.5c1.9.7 2.3.6 2.7.6a3 3 0 0 0 2-1.4 2.4 2.4 0 0 0 .2-1.4c-.1-.1-.3-.2-.6-.3Z"/></svg>
</a>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="صورة القطعة" hidden>
  <div class="lb-bd" id="lb-bd"></div>
  <button class="lb-x" id="lb-x" type="button" aria-label="إغلاق الصورة">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.2 4.8 12 10.6l5.8-5.8 1.4 1.4L13.4 12l5.8 5.8-1.4 1.4L12 13.4l-5.8 5.8-1.4-1.4L10.6 12 4.8 6.2Z"/></svg>
  </button>
  <button class="lb-nav lb-prev" id="lb-prev" type="button" aria-label="الصورة السابقة">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9.3 4.7 16.6 12l-7.3 7.3-1.4-1.4L13.8 12 7.9 6.1Z"/></svg>
  </button>
  <button class="lb-nav lb-next" id="lb-next" type="button" aria-label="الصورة التالية">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.7 4.7 7.4 12l7.3 7.3 1.4-1.4L10.2 12l5.9-5.9Z"/></svg>
  </button>
  <figure class="lb-fig"><img id="lb-img" alt=""><figcaption><b id="lb-name"></b><span id="lb-meta"></span></figcaption></figure>
</div>
<div class="off-wrap">
<button class="off-fab" id="off-fab" type="button" aria-label="العروض" aria-haspopup="dialog" aria-controls="off-sheet">
  <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.6 12.6l-8-8A2 2 0 0 0 11.2 4H6a2 2 0 0 0-2 2v5.2a2 2 0 0 0 .6 1.4l8 8a2 2 0 0 0 2.8 0l5.2-5.2a2 2 0 0 0 0-2.8ZM8.5 9A1.5 1.5 0 1 1 10 7.5 1.5 1.5 0 0 1 8.5 9Z"/></svg>
  {OFFERS_NEW}
</button>
<span class="fab-lab">العروض</span>
</div>
<script>{JS}</script>
</body>
</html>'''

# ---------- support bot (مساعد لوليتا) ----------
import bot_parts

BOT_DATA = {
    "wa": WA,
    "cats": [{"k": k, "label": l, "n": sum(1 for p in P if p["cat"] == k),
              "kw": bot_parts.BOT_KW.get(k, [])} for k, l in CATS if k != "all"],
    "cards": [{"n": p["name"], "c": p["cat"], "col": [c[0] for c in p["colours"]]} for p in P],
    "colours": ["أسود", "أبيض", "بيج", "بني", "كحلي", "أخضر", "نبيتي", "بمبي", "موف", "روز", "فضي", "ذهبي", "رمادي"],
}
page = page.replace('</style>', bot_parts.BOT_CSS + '\n</style>', 1)
page = page.replace(
    '</body>',
    bot_parts.BOT_HTML.replace('__WA__', WA)
    + '\n<script>' + bot_parts.BOT_JS.replace('__DATA__', json.dumps(BOT_DATA, ensure_ascii=False)).replace('__WA__', WA) + '</script>\n</body>',
    1)

open('/tmp/store/index.html','w',encoding='utf-8').write(page)
print('ok', len(page), len(P), total_colours)
