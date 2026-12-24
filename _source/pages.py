# Loaded by build.py: the pages that are not single tours.
import math
# the six words under the homepage About text: a line icon inside a painted window arch
# Line drawings for the six words on the homepage, one on each tall photo panel.
ICON = {
 "bespoke":'<path d="M53 7c3 2 2 6 0 8L17 51l-4 1 1-4L46 9c2-3 5-4 7-2zM49 11l-5 6"/><path d="M47 14c13 5 13 17 2 20s-19 6-13 14 17 2 22 10"/>',                       # needle and thread
 "fun":'<path d="M12 26c0-7 8-11 20-11s20 4 20 11c0 18-7 35-20 35S12 44 12 26zM14 20C8 17 6 10 9 4c3 6 8 7 13 11M50 20c6-3 8-10 5-16-3 6-8 7-13 11M27 14c-2-5 1-9 5-12 4 3 7 7 5 12M20 29c3-4 7-4 9 0M35 29c2-4 6-4 9 0M32 31l-3 8h6zM20 44c7 4 17 4 24 0-2 8-6 11-12 11s-10-3-12-11zM28 47v7M36 47v7"/>',   # festival mask
 "experienced":'<path d="M3 57l19-29 8 11 11-20 20 38zM34 32l5 5 4-4 5 3M41 19V3l13 5-13 5"/>',                                                                        # flag on a summit
 "small scale":'<circle cx="32" cy="18" r="8"/><path d="M17 54c0-14 5-21 15-21s15 7 15 21z"/><circle cx="11" cy="27" r="5"/><circle cx="53" cy="27" r="5"/><path d="M12 38C6 38 3 43 3 54h7M52 38c6 0 9 5 9 16h-7"/>',
 "meticulous":'<circle cx="32" cy="32" r="26"/><path d="M45 19l-8 18-18 8 8-18zM32 6v5M32 53v5M6 32h5M53 32h5"/><circle cx="32" cy="32" r="1.500"/>',                     # compass
 "memorable":'<path d="M32 3c7 8 9 12 9 16a9 9 0 0 1-18 0c0-4 2-8 9-16zM11 32h42c0 11-8 17-21 17S11 43 11 32zM32 49v5M19 60h26l-5-6H24z"/>',                           # butter lamp
}
def stop(w): return f'<svg class="ic" viewBox="0 0 64 64" aria-hidden="true">{ICON[w]}</svg>'
WPIC = {"bespoke":"laya-women","fun":"mask-dance","experienced":"caravan","small scale":"hiker-rock","meticulous":"punakha-jacaranda","memorable":"golden-lake"}      # photo behind each word
PLANE = '<path fill="currentColor" d="M0-15c2 0 3 3 3 6v5L16 4v4L3 4.500v7l5 4v3L0 16l-8 2.500v-3l5-4v-7L-16 8V4L-3-4v-5c0-3 1-6 3-6z"/>'
route = lambda d, x, y, r, vb, st="": f'<svg class="route" viewBox="0 0 {vb}" style="{st}" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="2.200" stroke-dasharray="7 7" stroke-linecap="round"/><g transform="translate({x} {y}) rotate({r})">{PLANE}</g></svg>'

byslug = {t[1]: t for t in T}
def live(n): return [l.strip() for l in open(f"{HERE}/live/{n}.txt", encoding='utf-8').read().split('\n') if l.strip()]
ps = lambda x: "".join(f"<p>{h(p)}</p>" for p in x)
def between(L, a, b=None):
    i = next(i for i, l in enumerate(L) if l.startswith(a)) + 1
    return L[i:next(j for j in range(i, len(L)) if L[j].startswith(b)) if b else None]
table = lambda head, rows: f'<div class="tbl" tabindex="0"><table><thead><tr>{"".join(f"<th scope=col>{x}</th>" for x in head)}</tr></thead><tbody>{"".join("<tr>"+"".join(f"<td>{x}</td>" for x in r)+"</tr>" for r in rows)}</tbody></table></div>'
def row(photo, title, body, foot="", id=""): return f'<article class="place"{f" id={id}" if id else ""}><div class="pimg">{img(photo,sizes="(max-width:760px) 92vw, 600px")}</div><div><h2>{h(title)}</h2>{body}{foot}</div></article>'
opts = "".join(f'<optgroup label="{h(n)}">{"".join(f"""<option value="{t[1]}">{h(t[2])}</option>""" for t in T if cat(t)==k)}</optgroup>' for k, n in GROUPS)
FORM = f'''<form id="enquiry"><label>First name<input name="first" autocomplete="given-name" required></label><label>Last name (optional)<input name="last" autocomplete="family-name"></label>
<label class="full">Email<input name="email" type="email" autocomplete="email" required></label>
<label class="full">Tour (optional)<select name="tour"><option value="">Not sure yet</option>{opts}<optgroup label="Something else"><option value="festival">Festival tour</option><option value="luxury">Luxury getaway</option><option value="occasion">Special request</option></optgroup></select></label>
<label class="full">Write a message<textarea name="message" required></textarea></label>
<div class="full" style="display:flex;gap:18px;flex-wrap:wrap;align-items:center"><button class="btn" style="width:auto">Write the email {ARROW}</button><button type="button" id="copy" class="expand" style="margin:0" hidden>Copy message</button></div>
<p class="full status" role="status">This opens your email app with the message filled in, ready for you to send.</p></form>'''
CONTACT = f'''<dl class="reach"><div><dt>Address</dt><dd>{ADDRESS}</dd></div><div><dt>Email</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div><div><dt>Tel</dt><dd><a href="tel:{PHONE.replace(" ","")}">{PHONE}</a></dd></div><div><dt>WhatsApp</dt><dd><a href="https://wa.me/{PHONE.replace(" ","").strip("+")}">{PHONE}</a></dd></div></dl><p class="social">{SOCIAL}</p>'''

WHY = live("why-us"); AB = live("about-bhutan"); HOME = live("home")
TT = next(l for l in HOME if l.startswith("We cater to every kind"))
CATS = [("Cultural tours","cultural-tours.html","monks-prayer"),("Trekking tours","trekking-tours.html","caravan"),("Festival tours","festival-tours.html","mask-dance"),("Special interest tours","special-interest-tours.html","cyclist-flags"),("Special requests","special-requests.html","sunrise-chorten")]
cats = f'<div class="cats">{"".join(f"""<a class="dcard" href="{u}">{img(p,sizes="(max-width:760px) 92vw, 640px")}<div><h3>{n}</h3><span class="ring">{ARR}</span></div></a>""" for n,u,p in CATS)}</div>'

# Live Google reviews. Paste the code from your Trustindex account between the quotes: the letters and numbers after "loader.js?".
TRUSTINDEX = ""
GOOGLE = "https://www.google.com/maps/search/?api=1&amp;query=Touch+Bhutan+Travel+Thimphu"
# Shown while TRUSTINDEX is empty: name, month, circle colour, opening words of the Google review
SAID = [("Alex M","December 2026","#2456a6","What an incredible experience with Touch Bhutan Travel! Tshering was an amazing guide – extremely…"),
 ("Gregory (Greg) Donworth","December 2026","#bf360c","Had a great 7 day trip in Bhutan led by Touch Bhutan Travel. The guide was incredibly knowledgeable…"),
 ("Sharon Rayner","November 2026","#5f7d8a","Spring from Touch Bhutan travel organised the most incredible cycling tour of Bhutan for us…")]
STARS = '<svg class="stars" viewBox="0 0 120 24" role="img" aria-label="5 out of 5 stars">'+"".join(f'<path transform="translate({i*24} 0)" d="M12 1.800l3.100 6.500 7.100.900-5.200 4.900 1.300 7.100L12 17.700l-6.300 3.500L7 14.100 1.800 9.200l7.100-.900z"/>' for i in range(5))+'</svg>'
GLOGO = '<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.500c3.540 0 6.710 1.220 9.210 3.600l6.850-6.850C35.900 2.380 30.470 0 24 0 14.620 0 6.510 5.380 2.560 13.220l7.980 6.190C12.430 13.720 17.740 9.500 24 9.500z"/><path fill="#4285F4" d="M46.980 24.550c0-1.570-.150-3.090-.380-4.550H24v9.020h12.940c-.580 2.960-2.260 5.480-4.780 7.180l7.730 6c4.510-4.180 7.090-10.360 7.090-17.650z"/><path fill="#FBBC05" d="M10.530 28.590c-.480-1.450-.760-2.990-.760-4.590s.270-3.140.760-4.590l-7.980-6.190C.920 16.460 0 20.120 0 24s.920 7.540 2.560 10.780l7.970-6.190z"/><path fill="#34A853" d="M24 48c6.480 0 11.930-2.130 15.890-5.810l-7.730-6c-2.150 1.450-4.920 2.300-8.160 2.300-6.260 0-11.570-4.220-13.470-9.910l-7.980 6.190C6.510 42.620 14.620 48 24 48z"/></svg>'
BUBBLES = '<svg class="stars bub" viewBox="0 0 120 24" role="img" aria-label="5 out of 5 on Tripadvisor">'+"".join(f'<circle cx="{i*24+11}" cy="12" r="9.500"/>' for i in range(5))+'</svg>'
# Tripadvisor: name, month written, circle colour, the review's own headline, number of the review in its Tripadvisor address
TOLD = [("LC Tee","December 2026","#7a4b8c","A Second Journey to Bhutan – Discovering the Heart of Central Bhutan with Touch Bhutan Travel","r1089080227"),
 ("Izabella A","December 2026","#2f6f5e","Wonderful experience!","r1087679213"),
 ("Greg D","December 2026","#8a5a1f","Group trip to Bhutan","r1087586672")]
def said(n, when, c, t, ta=""): return f'''<article class="rev"><header><span class="who" style="background:{c}" aria-hidden="true">{n[0]}</span><div><h3>{h(n)}</h3><p>{when}</p></div></header>{BUBBLES if ta else STARS}<p class="txt{" ttl" if ta else ""}">{h(t)}</p><a class="rm" href="{TRIP.replace("Attraction_Review","ShowUserReviews").replace("-Reviews-",f"-{ta}-") if ta else GOOGLE}" target="_blank" rel="noopener" aria-label="Read more of {h(n)}'s review on {"Tripadvisor" if ta else "Google"}">Read more</a><p class="src">{"" if ta else GLOGO}<span>Posted on<b>{"Tripadvisor" if ta else "Google"}</b></span></p></article>'''
cards = lambda L: f'<div class="ti revs" tabindex="0" role="region" aria-label="Traveller reviews">{"".join(said(*x) for x in L)}</div>'
REVIEWS = f'<div class="ti"><script defer async src="https://cdn.trustindex.io/loader.js?{TRUSTINDEX}"></script></div>{cards(TOLD)}' if TRUSTINDEX else cards(SAID+TOLD)
SPEC = live("special-requests")      # homepage strip: the six occasions named in Special Request.docx, each with a photo
OCC = [("monks-prayer","Buddhist weddings"),("gallery/culture-49","Anniversaries"),("couple-overlook","Honeymoons"),("food-spread","Birthdays"),("gallery/culture-48","Conferences"),("monk-dochula","Talks on Buddhism")]
def occ(n):
    if "/" not in n: return img(n,sizes="(max-width:760px) 130vw, 960px",alt="")
    w, hh = Image.open(f"{ROOT}/assets/img/{n}.webp").size; return f'<img src="assets/img/{n}.webp" width="{w}" height="{hh}" loading="lazy" alt="">'
TRAIL = '<svg class="trail" viewBox="0 0 1600 420" preserveAspectRatio="none" aria-hidden="true"><path d="M800 0C800 90 1010 70 1180 96S1530 190 1380 262 1130 300 1130 420"/></svg>'

page("index.html","Touch Bhutan Travel | Luxury tours and adventure treks","Bespoke tours to Bhutan: cultural tours, Himalayan treks, festivals and special interest journeys, planned by a small Bhutanese company.",f'''
<section class="hero-photo hero"><video autoplay muted loop playsinline preload="metadata" poster="assets/video/hero-poster.webp" aria-hidden="true" tabindex="-1"><source src="assets/video/hero-small.mp4" type="video/mp4" media="(max-width:760px)"><source src="assets/video/hero.mp4" type="video/mp4"></video><button class="vid" type="button">Pause video</button><div class="wrap"><div class="hero-copy"><h1>Touch the untouched</h1><p class="sub">{TT}</p>{btn("tours.html","Tours & Treks")}</div></div></section>

<section class="about" id="about">
<div class="agrid"><div class="acopy"><p class="hand">Why Touch Bhutan Travel?</p><h2>Uncover the difference</h2><p class="sub">{h(WHY[2])}</p>{btn("why-us.html","Learn more")}</div>
<figure class="aview">{img("window-clouds",sizes="(max-width:900px) 100vw, 60vw")}</figure></div>
<ul class="lux">{"".join(f"""<li>{img(WPIC[w.strip().lower()],sizes="(max-width:760px) 90vw, 700px",alt="")}{stop(w.strip().lower())}<span>{h(w.strip().capitalize())}</span></li>""" for w in WHY[1].split("|"))}</ul></section>

<section class="sec"><div class="wrap"><div class="center"><h2>Tours & Treks</h2></div>{cats}</div></section>

<section class="sec why"><figure>{img("tigers-nest",sizes="(max-width:1000px) 90vw, 1300px")}</figure>
<div class="whytext"><h2>Why Bhutan?</h2><p class="whylead">{h(AB[2].split(". ",1)[0])}.</p><p>{h(AB[2].split(". ",1)[1])}</p>{btn("about-bhutan.html","About Bhutan")}</div>
<figure>{img("monk-dochula",sizes="(max-width:1000px) 70vw, 1100px")}</figure></section>

<section class="sec reviews"><div class="wrap"><h2>Testimonials</h2>{REVIEWS}</div></section>

<section class="reel occ"><div class="wrap"><div class="bar"><h2>Special requests</h2>{btn("special-requests.html","Learn more")}</div><p class="lead2">{h(next(l for l in SPEC if l.startswith("At Touch Bhutan Travel, we understand")))}</p></div>
<div class="strip" tabindex="0" role="region" aria-label="Special occasions, scrolls sideways">{"".join(f'<figure>{occ(n)}<figcaption>{c}</figcaption></figure>' for n,c in OCC)}</div><div class="dots" aria-label="Occasions pages" role="group"></div>
<div class="wrap occtext"><h3>Everything is within our touch</h3><p>{h(next(l for l in SPEC if l.startswith("With our exceptional")))}</p></div></section>

<section class="camp" id="contact"><img class="peaks" src="assets/img/peaks.webp" width="1920" height="573" loading="lazy" alt="">{TRAIL}
<div class="wrap campgrid"><div class="over"><figure class="f1">{img("ridge-view",sizes="(max-width:760px) 70vw, 420px")}</figure><figure class="f2">{img("tent-night",sizes="(max-width:760px) 70vw, 460px")}</figure></div><div class="ask"><h2>Have questions? Message us.</h2>{btn("contact.html","Contact us")}</div></div></section>''',close=False)

# ---- why us
page("why-us.html","Why us | Touch Bhutan Travel","A small Bhutanese travel company led by Tshering Jamtsho, planning bespoke tours and treks across Bhutan.",
 hero("prayer-flags-view","Why Touch Bhutan Travel?",WHY[1].replace(" | ",", ").capitalize())+f'''<section class="sec"><div class="wrap split"><div class="prose"><h2>Small is mighty</h2>{ps(WHY[2:4])}</div><div class="pimg">{img("window-clouds",sizes="(max-width:760px) 92vw, 600px")}</div></div></section>
<section class="sec"><div class="wrap split"><div class="pimg">{img("food-spread",sizes="(max-width:760px) 92vw, 600px")}</div><div class="prose"><h2>The real Bhutan</h2>{ps(WHY[4:6])}</div></div></section>
<section class="sec"><div class="wrap split"><div class="prose"><h2>Beyond cookie-cutter itineraries</h2>{ps(WHY[6:8])}<p style="margin-top:28px">{btn("tours.html","Tours & Treks")}</p></div><div class="pimg">{img("jomolhari-flags",sizes="(max-width:760px) 92vw, 600px")}</div></div></section>
<section class="sec letter"><div class="wrap" style="grid-template-columns:minmax(0,1fr) minmax(0,1.5fr)"><h2>A promise from our CEO</h2><blockquote>{ps(WHY[8:10])}<footer>Tshering Jamtsho<small>CEO of Touch Bhutan Travel</small></footer></blockquote></div></section>''',pic="prayer-flags-view")

# ---- about bhutan
TOP = [("The people","laya-women"),("The spirituality of the land","tigers-nest"),("The stunning Himalayan landscape","jomolhari-lake"),("The colourful Buddhist festivals","mask-dance"),("The diversity of flora and fauna","rhododendron"),("The architecture","punakha-jacaranda"),("Luxurious resorts and unique stays","clouds-sunset"),("The trekking and adventure","cyclists-pass")]
LINK = {"The colourful Buddhist festivals":("festival-tours.html","Festival tours"),"The diversity of flora and fauna":("bird-watching-tour.html","Bird watching"),"Luxurious resorts and unique stays":("luxury-getaways.html","Luxury getaways"),"The trekking and adventure":("trekking-tours.html","Trekking tours"),"The people":("cultural-tours.html","Cultural tours")}
page("about-bhutan.html","About Bhutan | Touch Bhutan Travel","The people, the spirituality, the Himalayan landscape, festivals, wildlife, architecture, stays and adventure that make Bhutan a must-visit destination.",
 hero("village-road","About Bhutan")+f'''<section class="sec"><div class="wrap center intro"><h2>Why Bhutan?</h2><p>{h(AB[2])}</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="center span">What makes Bhutan a must-visit destination?</h2>{"".join(row(p,n,ps(between(AB,n,TOP[i+1][0] if i+1<len(TOP) else None)).replace("spell bound","spellbound"),f'<p style="margin-top:24px">{more(*LINK[n])}</p>' if n in LINK else "") for i,(n,p) in enumerate(TOP))}</div></section>''',pic="village-road")

# ---- tours & treks, and the five lists
page("tours.html","Tours & Treks in Bhutan | Touch Bhutan Travel","Cultural tours, trekking tours, festival tours, special interest tours and special requests in Bhutan.",
 hero("ridge-view","Tours & Treks",TT)+f'''<section class="sec"><div class="wrap">{cats}</div></section><section class="sec" style="padding-top:0"><div class="wrap"><div class="center"><h2>All tours</h2></div>{tabs("All")}<p class="center" id="count" aria-live="polite" style="margin:-22px 0 26px"></p><div class="tours">{"".join(tcard(t) for t in T)}</div></div></section>''',pic="ridge-view")

def items(n):
    out, cur = [], []
    for l in live(n)[1:]:
        if l == "View": out.append(cur); cur = []
        elif l != "New" or cur: cur.append(l)
    return out
def facts(t):
    x = [f"{t[4]} days"] + ([f"Level {t[5]}" if t[5][0].isdigit() else t[5]] if t[5] else []) + ([f"From {usd(low(t[1]))} per person"] if low(t[1]) else [])
    return '<p class="facts">' + "".join(f"<span>{h(a)}</span>" for a in x) + '</p>'
def listing(n, slugs):
    L = items(n); assert len(L) == len(slugs), (n, len(L)); o = ""
    for it, s in zip(L, slugs):
        if s.endswith('.html'): u, p, f = s, {"trekking-information.html":"tent-night","luxury-getaways.html":"clouds-sunset"}[s], ""
        else: t = byslug[s]; u, p, f = s + ".html", t[9], facts(t)
        sub = f"<p class='hand'>{h(it[1])}</p>" if len(it) > 2 and len(it[1]) < 40 else ""
        o += row(p, it[0], sub + ps(fix(x) for x in it[2 if sub else 1:]), f + f'<p style="margin-top:24px">{more(u,"View "+("details" if s.endswith(".html") else "tour"))}</p>')
    return o
happy = byslug["6-day-happiness-tour"]
def own(s):                                     # a tour that is in the documents but not in the live site's list
    t = byslug[s]; return row(t[9], t[2], ps(parse(t[0], s)[0][:2]), facts(t)+f'<p style="margin-top:24px">{more(s+".html","View tour")}</p>')
page("cultural-tours.html","Cultural tours in Bhutan | Touch Bhutan Travel","Cultural tours of 6 to 13 days through Paro, Thimphu, Punakha, Phobjikha and Bumthang.",
 hero("dochula-snow","Cultural tours")+f'<section class="sec"><div class="wrap">{row(happy[9],"6 day Happiness tour",ps([happy[7]]),facts(happy)+f"""<p style="margin-top:24px">{more(happy[1]+".html","View tour")}</p>""")}{listing("cultural-tours",["7-day-cultural-tour","9-day-cultural-tour","10-day-cultural-tour","13-day-cultural-tour"])}</div></section>',active="tours.html",pic="dochula-snow")
page("trekking-tours.html","Trekking tours in Bhutan | Touch Bhutan Travel","The Trans Bhutan Trail, Snowman, Snow Leopard, Jomolhari, Druk Path, Dagala Thousand Lakes and Nub Tshonapata treks.",
 hero("twin-lakes","Trekking tours")+f'<section class="sec"><div class="wrap">{listing("trekking-tours",["trekking-information.html","trans-bhutan-trail","snowman-trek","snow-leopard-trek","jomolhari-trek","druk-path-trek","dagala-thousand-lakes-trek","nub-tshonapata-trek"])}</div></section>',active="tours.html",pic="twin-lakes")
page("special-interest-tours.html","Special interest tours in Bhutan | Touch Bhutan Travel","Mountain biking, cycling, short hikes, bird watching, fly fishing, motorcycling and luxury getaways in Bhutan.",
 hero("motorbike-bend","Special interest tours")+f'<section class="sec"><div class="wrap">{listing("special-interest-tours",["hidden-bike-trails-of-the-himalayas","short-hikes-in-bhutan","bhutan-freedom-cycling","bird-watching-tour","fly-fishing-tour","luxury-getaways.html","motorcycle-grand-tour","wanderlust-bhutan"])}{own("great-bhutan-bicycle-journey")}{own("hidden-trails-of-himalayas")}</div></section>',active="tours.html",pic="motorbike-bend")

FEST=[("Punakha Tshechu","Punakha","Early March"),("Gasa Tshechu","Gasa","Late March"),("Paro Tshechu","Paro","Early April"),("Kurjey Lhakhang Tshechu","Bumthang","Late June"),("Thimphu Tshechu","Thimphu","Late September"),("Gangtey Tshechu","Gangtey, Wangdue Phodrang","Late September"),("Jakar Tshechu","Bumthang","Late October"),("Dechenphu Tshechu","Thimphu","Late October"),("Jambay Tshechu","Bumthang","Late October"),("Royal Highland Festival (involves trekking)","Laya","Late October"),("Black Necked Crane Tshechu","Phobjikha valley, Wangdue Phodrang","Mid November"),("Trongsa Tshechu","Trongsa","Mid to late December")]
F = live("festival-tours")
page("festival-tours.html","Festival tours and calendar | Touch Bhutan Travel","Design a trip to Bhutan around a Buddhist festival. A calendar of tshechus from Punakha to Laya.",
 hero("dancers-line","Festival tours",F[1])+f'''<section class="sec"><div class="wrap split"><div class="prose">{ps(F[2:5])}</div><div class="pimg">{img("mask-dance",sizes="(max-width:760px) 92vw, 600px")}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap split"><div class="pimg">{img("thimphu-tshechu",sizes="(max-width:760px) 92vw, 600px")}</div><div class="prose">{ps(F[5:7])}<h3>{h(F[7])}</h3><ol class="steps">{"".join(f"<li><i>{i+1}</i>{h(x)}</li>" for i,x in enumerate(F[8:11]))}</ol></div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap" style="max-width:980px"><h2 class="center" style="margin-bottom:40px">Festival calendar</h2>{table(("Festival","Town","Month"),FEST)}<p class="after">{btn("contact.html?tour=festival","Contact us")}</p></div><div class="wrap pics">{img("highland-festival")}{img("laya-women")}{img("thimphu-crowd")}</div></section>''',active="tours.html",pic="dancers-line")

R = live("special-requests")
page("special-requests.html","Special requests | Touch Bhutan Travel","Buddhist weddings, anniversaries, honeymoons, birthdays, conferences and talks on Buddhism in Bhutan.",
 hero("sunrise-chorten","Special requests","Buddhist weddings, anniversaries, honeymoons, birthdays, conferences and talks on Buddhism")+f'''<section class="sec"><div class="wrap center intro"><p>{h(R[2])}</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap">{row("food-table",R[3],ps(R[4:5]))}{row("monks-prayer","Talks on Buddhism",ps(R[5:6]))}{row("chortens","We make the impossible possible",ps(R[6:7]+[R[7]+"."]),f'<p style="margin-top:28px">{btn("contact.html?tour=occasion","Contact us")}</p>')}</div></section>''',active="tours.html",pic="sunrise-chorten")

LUX={"Thimphu":[("Amankora Thimphu","aman.com/resorts/amankora/accommodation/lodges/thimphu-lodge"),("Pemako Thimphu","pemakohotels.com/thimphu/"),("Norkhil Boutique Hotel & Spa","norkhil.com"),("Le Méridien Thimphu","marriott.com/en-us/hotels/pbhmd-le-meridien-thimphu/overview"),("Six Senses Thimphu","sixsenses.com/en/resorts/bhutan/lodges/six-senses-thimphu"),("dusitD2 Yarkay Thimphu","dusit.com/dusitd2-yarkay-thimphu")],
"Paro":[("Amankora Paro","aman.com/resorts/amankora/accommodation/lodges/paro-lodge"),("COMO Uma Paro","comohotels.com/bhutan/como-uma-paro"),("Six Senses Paro","sixsenses.com/en/resorts/bhutan/lodges/six-senses-paro"),("Bhutan Spirit Sanctuary","bhutanspiritsanctuary.com"),("Zhiwaling Heritage","zhiwalingheritage.com"),("Le Méridien Paro Riverfront","marriott.com/en-us/hotels/pbhpr-le-meridien-paro-riverfront/overview"),("Tenzinling luxury tents","tenzinlinghotels.com")],
"Punakha":[("Amankora Punakha","aman.com/resorts/amankora/accommodation/lodges/punakha-lodge"),("Pemako Punakha","pemakohotels.com/punakha/"),("Dhensa","dhensa.com/"),("COMO Uma Punakha","comohotels.com/bhutan/como-uma-punakha"),("Six Senses Punakha","sixsenses.com/en/resorts/bhutan/lodges/six-senses-punakha")],
"Gangtey":[("Gangtey Lodge","gangteylodge.com"),("Amankora Gangtey","aman.com/resorts/amankora/accommodation/lodges/gangtey-lodge"),("Six Senses Gangtey","sixsenses.com/en/resorts/bhutan/lodges/six-senses-gangtey")],
"Bumthang":[("Amankora Bumthang","aman.com/resorts/amankora/accommodation/lodges/bumthang-lodge"),("Six Senses Bumthang","sixsenses.com/en/resorts/bhutan/lodges/six-senses-bumthang")]}
X = live("luxury-getaways"); intro = [l for l in X[:X.index("THIMPHU")] if len(l) > 100]
place = lambda n: X[X.index(n.upper())+1].replace("fortress, and a serene ambience, will leave any","fortress, and a serene ambience, Punakha will leave any")
page("luxury-getaways.html","Luxury getaways around Bhutan | Touch Bhutan Travel","Individually curated journeys around Bhutan's finest lodges in Thimphu, Paro, Punakha, Gangtey and Bumthang.",
 hero("clouds-sunset","Luxury getaways around Bhutan","Individually curated journeys")+f'''<section class="sec"><div class="wrap center intro">{ps(intro)}<p><strong>Additional charges apply.</strong></p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap">{"".join(row(p,n,ps([place(n)]),('<p>Another option if you want to have a glamping experience is the luxury tent accommodation by the <a href="https://www.tenzinlinghotels.com" target="_blank" rel="noopener">Tenzinling hotel group</a>.</p>' if n=="Paro" else "")+"<ul class='lodges'>"+"".join(f'<li><a href="https://{"" if u.startswith("bhutanspirit") else "www."}{u}" target="_blank" rel="noopener">{h(x)}</a></li>' for x,u in LUX[n])+"</ul>") for n,p in [("Thimphu","chortens"),("Paro","paro-dzong"),("Punakha","punakha-valley"),("Gangtey","phobjikha-green"),("Bumthang","buckwheat")])}</div></section>''',active="tours.html",pic="clouds-sunset")

K = live("trekking-information")
SECS = ["Sleeping bag information","How do I prepare for the trek?","A note on high altitude trekking","Sleeping arrangements and meals","Essential packing list"]
kin = between(K,"What's included","Airfares"); kex = ["Airfares"]+between(K,"Airfares","What's not included")
page("trekking-information.html","Trekking information | Touch Bhutan Travel","What is included on a Bhutan trek, how to prepare, altitude, sleeping bags, camp meals and a packing list.",
 hero("tent-sunrise","Trekking information",K[1])+f'''<section class="sec"><div class="wrap prose" style="max-width:940px"><div class="lists"><div><h2>What's included</h2>{ul(x.replace("Dinning","Dining") for x in kin)}</div><div><h2 style="margin-top:0">What's not included</h2>{ul(kex)}</div></div>
{"".join(f"<h2>{h(a)}</h2>"+(ul(x.replace("bag…..waterproof","bag, waterproof") for x in between(K,a)) if a.startswith("Essential") else ps(between(K,a,SECS[i+1]))) for i,a in enumerate(SECS))}
<p style="margin-top:44px">{btn("trekking-tours.html","Trekking tours")}</p></div></section>''',active="tours.html",pic="tent-sunrise")

# ---- faq
Q, cur = [], None
for l in live("faq")[2:]:
    if l.endswith('?') and l not in ("What’s included?","What’s not included?"): cur = [l, []]; Q.append(cur)
    elif cur: cur[1].append(l)
climate=[r.split() for r in """January 9.4/-5.8 12.3/-2.6 17/4.3 13/-0.2 10.8/-5.1
February 13/1.5 14.4/0.6 19/7.8 13.9/0.4 10/-1.4
March 14.5/0.6 16.6/3.9 22.8/10.4 16.7/4.4 16.2/3.5
April 17.6/4.6 20/7.1 26.2/12.9 20.1/6.6 18.7/3.9
May 23.5/10.6 22.5/13.1 29.1/17.7 21/11.6 21.3/9.5
June 25.4/14.1 24.4/15.2 29.2/20.1 22.2/13.6 22.5/13.5
July 26.8/14.9 25.9/15.6 30.4/20.5 25.3/15.3 24.1/13.6
August 25.3/14.7 25/15.8 29.1/20 23.8/15 23/13.7
September 23.4/11.7 23.1/15 27.5/19.1 22.6/14.2 21.6/12.1
October 18.7/7.4 21.9/10.4 26.1/14.7 21.8/11.7 19.5/5.9
November 13.9/1.4 17.9/5 22.6/9.6 19.8/6.4 16.1/-0.5
December 11.2/-1.7 14.5/-1.1 19.1/6.3 18.2/2.5 12.3/-2.3""".split('\n')]
climate=[[r[0]]+[x.replace('/',' / ').replace('-','−') for x in r[1:]] for r in climate]
def ans(q):
    k, a = q; st = k.startswith
    if st("How much does it"):
        sdf = [i for i, l in enumerate(a) if "12 years will" in l or "between 6 and 12" in l or "not yet turned 6" in l]
        return ps(a[:sdf[0]]) + table(("Traveller","SDF per person, per night"),[("Above 12 years","US$100"),("6 to 12 years","US$50"),("Under 6 years","Free")]) + "<div style='height:22px'></div>" + ps(a[sdf[-1]+1:])
    if st("What’s included in"):
        i, j = a.index("What’s included?"), a.index("What’s not included?")
        return ps(a[:i]) + f"<div class='lists'><div><h4>Included</h4>{ul(a[i+1:j])}</div><div><h4>Not included</h4>{ul(a[j+1:])}</div></div>"
    if st("If I go on a trek"): return '<p>Please see <a href="trekking-information.html">Trekking information</a> for everything you need to know.</p>'
    if st("What is the procedure"): return ps(a[:1]) + "<ol>" + "".join(f"<li>{h(p)}</li>" for p in a[1:4]) + "</ol>" + ps(a[4:])
    if st("What is your cancellation"): return table(("When you tell us","Charge"),[("More than 30 days before travel","2.5% of tour cost"),("15 to 30 days before","5% of tour cost"),("Less than 15 days before","10% of tour cost"),("Less than 4 days before","15% of tour cost"),("After you arrive in Bhutan","20% of the cost of your remaining days")]) + "<p style='margin-top:20px'>If you postpone or bring forward your tour, there is no charge for changing your travel date.</p><h4>Drukair and Bhutan Airlines fare refunds</h4>" + table(("Ticket cancelled","Refund"),[("More than 30 days before travel","90%"),("10 to 29 days before","75%"),("4 to 9 days before","50%"),("3 days or less before","None")]) + "<p style='margin-top:20px'>A rescheduled ticket cannot be refunded, and a fee applies each time a date is changed.</p>"
    if st("What time of year"): return ps(a[:2]) + "<p>Average high and low temperatures in °C:</p>" + table(("Month","Paro","Thimphu","Punakha","Trongsa","Bumthang"),climate)
    if st("What about altitude"): return ps(a) + table(("Place","Metres","Feet"),[("Phuentsholing","300","985"),("Punakha","1,310","4,300"),("Wangdue Phodrang","1,310","4,300"),("Mongar","1,700","5,580"),("Trashiyangtse","1,850","6,070"),("Trongsa","2,200","7,215"),("Paro","2,250","7,382"),("Thimphu","2,350","7,710"),("Korila pass","2,450","8,038"),("Bumthang","2,800","9,185"),("Phobjikha (Gangtey)","2,900","9,510"),("Dochu La pass","3,150","10,334"),("Pele La pass","3,420","11,220"),("Yutong La pass","3,425","11,269"),("Chele La pass","3,700","12,139"),("Thrumshing La pass","3,750","12,303"),("Trashigang","3,773","12,375")])
    if st("What type of acc"): return ps(a[:1]) + '<p>There is also the option of paying extra for luxury accommodation. See <a href="luxury-getaways.html">Luxury getaways</a>.</p>'
    if st("What power"): return "<p>Bhutan uses socket types C (Europe, Asia and South America) and D (India). Converters are available in most hardware shops. Bhutan’s power supply is 240V.</p>"
    return ps(a)
page("faq.html","FAQ | Touch Bhutan Travel","Costs, booking, visas, flights, seasons, altitude, food, dress and other common questions about travelling to Bhutan.",
 hero("dochula-walk","FAQ",live("faq")[1])+f'<section class="sec"><div class="wrap" style="max-width:940px">{"".join(f"""<details{' id="cancellation"' if q[0].startswith("What is your canc") else ""}><summary><span>{h(q[0])}</span></summary><div class="ans">{ans(q)}</div></details>""" for q in Q)}</div></section>',pic="dochula-walk")

# ---- terms: text in live/terms.txt (## section, ### small heading, * list, | table row)
def terms(L):
    out, i = "", 0
    while i < len(L):
        l = L[i]
        if l[:2] in ("* ", "| "):
            j = i
            while j < len(L) and L[j][:2] == l[:2]: j += 1
            rows = [x[2:] for x in L[i:j]]; i = j
            if l[0] == "*": out += "<ul>" + "".join("<li>" + (f"<strong>{h(x.split(': ',1)[0])}:</strong> {h(x.split(': ',1)[1])}" if ": " in x[:32] else h(x)) + "</li>" for x in rows) + "</ul>"
            else: out += '<div class="tbl"><table class="ptab"><tbody>' + "".join(f'<tr><th scope="row">{h(a.strip())}</th><td>{h(b.strip())}</td></tr>' for a, b in (x.split("|") for x in rows)) + "</tbody></table></div>"
            continue
        if l.startswith("### "): out += f"<h3>{h(l[4:])}</h3>"
        elif l.startswith("## "): out += f'<h2 id="{re.sub("[^a-z]+","-",l[3:].lower())}">{h(l[3:])}</h2>'
        else: out += f"<p>{h(l)}</p>"
        i += 1
    return out
TC = live("terms")
page("terms.html","Terms and conditions | Touch Bhutan Travel","Reservations, payments, visas, cancellations, date changes, airline refunds, insurance and privacy when you travel with Touch Bhutan Travel.",
 hero("village-road","Terms and conditions")+f'<section class="sec"><div class="wrap prose terms" style="max-width:940px"><p class="lead2">{h(TC[1])}</p>{terms(TC[2:])}<p style="margin-top:44px">{btn("contact.html","Contact us")}</p></div></section>',pic="village-road")

# ---- gallery and contact
GAL = ["tigers-nest","dancers-line","twin-lakes","yak-herder","punakha-jacaranda","monks-prayer","caravan","laya-women","buckwheat","mask-dance","dochula-snow","cyclist-flags","rhododendron","camp-snow","sunbird","highland-drums","phobjikha","yak-pompom","covered-bridge","golden-lake","black-hat","rice-terraces","mahseer","jomolhari-lake","food-spread","motorbike-road","sunrise-chorten","cranes","tent-night","harvest"]
GKIND = {"adventure":["caravan","cyclist-flags","camp-snow","motorbike-road","tent-night"],"festival":["dancers-line","laya-women","mask-dance","highland-drums","yak-pompom","black-hat"],"wildlife":["rhododendron","sunbird","mahseer","cranes"],"landscape":["twin-lakes","buckwheat","phobjikha","golden-lake","rice-terraces","jomolhari-lake","sunrise-chorten"]}
gkind = lambda n: next((k for k, v in GKIND.items() if n in v), "culture")
wall = [img(p,sizes="(max-width:760px) 46vw, 420px").replace("<img ",f'<img data-k="{gkind(p)}" ',1) for p in GAL]
extra = []
for l in open(f"{HERE}/gallery.txt", encoding="utf-8"):      # more photos: name | description | original file
    if l.count("|") == 2 and l[0] != "#":
        n, a, _ = l.strip().split("|"); w, hh = Image.open(f"{ROOT}/assets/img/gallery/{n}.webp").size
        extra.append((int(n[-2:]), f'<img data-k="{n[:-3]}" src="assets/img/gallery/{n}.webp" width="{w}" height="{hh}" loading="lazy" alt="{h(a)}">'))
wall += [x for _, x in sorted(extra, key=lambda e: e[0])]    # themes mixed together
gtabs = '<div class="tabs photos" role="group" aria-label="Filter photographs">' + "".join(f'<button data-k="{k}" aria-pressed="{"true" if k == "all" else "false"}">{n}</button>' for k, n in (("all","All"),("landscape","Landscape"),("culture","Culture"),("festival","Festivals"),("adventure","Adventure"),("wildlife","Flora and fauna"))) + '</div>'
page("gallery.html","Gallery | Touch Bhutan Travel","Photographs of Bhutan: landscapes, festivals, treks, wildlife and people.",
 hero("snow-valley","Gallery")+f'<section class="sec"><div class="wrap"><h2 class="skip">Photographs</h2>{gtabs}<div class="wall">{"".join(wall)}</div><p class="after">{more(INSTA,"More on Instagram")}</p></div></section>',pic="snow-valley")
page("contact.html","Contact | Touch Bhutan Travel","Message Touch Bhutan Travel in Thimphu by email, phone or WhatsApp.",
 hero("phobjikha","Contact","Have questions? Message us.")+f'<section class="sec"><div class="wrap split top"><div><h2>Touch Bhutan Travel</h2>{CONTACT}</div><div class="card">{FORM}</div></div></section>',close=False,pic="phobjikha")

exec(open(os.path.join(HERE, 'flights.py'), encoding='utf-8').read())

urls=sorted(f for f in os.listdir(ROOT) if f.endswith('.html'))
open(f"{ROOT}/sitemap.xml",'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>https://touchbhutantravel.com/{'' if u=='index.html' else u}</loc></url>" for u in urls)+'</urlset>')
open(f"{ROOT}/robots.txt",'w').write("User-agent: *\nAllow: /\nDisallow: /_source/\nSitemap: https://touchbhutantravel.com/sitemap.xml\n")
print(len(urls),'pages')
