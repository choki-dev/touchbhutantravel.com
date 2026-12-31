"""Rebuilds every HTML page. Run from the website folder: python _source/build.py"""
import os, re, sys
from html import escape as h
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tours import T, GROUPS, PRICES, STATS, INTRO7, NOTES, MAPS, PICMAPS, TAG, TREKDAYS, DOCPICS, MAINALT, POS
from details import START, details
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); GN = dict(GROUPS)
MAIL = "hello@touchbhutantravel.com"
DOC = {t[1]: details(t[0], t[4]) for t in T}; PRICES.update({s: d['prices'] for s, d in DOC.items() if d})      # prices written in a tour's document win
PHOTOS = {}                                          # page -> [(photo, kind, description)], from photos.txt
for l in open(f"{HERE}/photos.txt", encoding="utf-8"):
    if l.count("|") == 4 and l[0] != "#":
        n_, k_, a_, t_, _ = l.split("|")
        for s_ in t_.split(): PHOTOS.setdefault(s_, []).append((n_, k_, a_))
ARROW = ""      # no arrows in buttons
ARR = '<svg viewBox="0 0 16 12" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M0 6h14M9.5 1l5 5-5 5"/></svg>'
ALT = {'paro-airport':'A plane landing on the runway at Paro airport','cyclist-clouds':'A cyclist on a high road above the clouds','cyclist-bridge':'A cyclist crossing an iron bridge','cyclists-climb':'Cyclists climbing a winding mountain road','bikers-hills':'Mountain bikers looking over terraced hills','biker-valley':'A rider under a bright sun in a wide valley','bikers-flags':'Riders resting beneath prayer flags','biker-open':'A rider crossing an open valley floor','tigers-nest':"Taktsang Monastery, the Tiger's Nest, on its cliff above the Paro valley",'punakha-jacaranda':'Punakha Dzong behind purple jacaranda trees beside the river','monks-prayer':'Monks at prayer in a painted temple hall','buckwheat':'A field of pink buckwheat below forested hills','dochula-snow':'The chortens of Dochu La under snow','ridge-view':'A walker in a yellow jacket facing a line of snow peaks','golden-lake':'A mountain lake lit gold at sunset','alpine-lake':'A high mountain lake beneath snowy ridges','jomolhari-lake':'A deep blue lake below two snow peaks','pack-horses':'Pack animals crossing a snowy slope below a sharp white peak','caravan':'A pack caravan passing a wall of snow mountains','village-road':'A man in a gho walking past tall prayer flags','couple-overlook':'Two hikers on a grassy outcrop above a wide valley','hiker-rock':'A hiker resting on a rock above blue ridges','cyclist-flags':'A cyclist passing a bank of white prayer flags','cyclists-pass':'Cyclists stopping at a mountain pass to look at the peaks','mtb-trail':'Two mountain bikers riding a trail under prayer flags','motorbike-road':'A motorcyclist on an empty valley road','motorbike-bend':'A touring motorcycle parked on a mountain bend','sunbird':'A red-breasted sunbird on a branch','pheasant':'Close view of a kalij pheasant','vulture':'A vulture landing on river stones','mahseer':'A fisherman in the river holding a golden mahseer','river-peak':'A river running from a snow peak','paro-dzong':'Paro Dzong below snow-dusted mountains','thimphu-tshechu':'Crowds at a festival beside the tower of Tashichho Dzong','thimphu-crowd':'Thousands gathered for the Thimphu festival','phobjikha':'The broad open floor of the Phobjikha valley','phobjikha-green':'Green fields and morning mist in the Phobjikha valley','bumthang':'Farmhouses and low cloud in the Bumthang valley','twin-lakes':'Twin blue lakes leading up to snow peaks','yak-lakes':'A yak above twin mountain lakes','black-hat':'A black hat dancer spinning at a festival','dancers-wide':'Costumed dancers whirling in a dzong courtyard','dancers-line':'A line of festival dancers in brocade robes','mask-dance':'Masked dancers leaping in bright silk','highland-drums':'Drummers and tall flags in front of a jagged peak','yak-pompom':'A resting yak wearing a red wool headdress','yak-herder':'A herder leading a decorated yak','laya-women':'Two women in the pointed bamboo hats of Laya','window-clouds':'Painted monastery windows looking over a sea of cloud','food-spread':'Bowls of Bhutanese dishes on a woven cloth','food-table':'Bhutanese dishes with buckwheat noodles on a wooden table','tent-sunrise':'A green tent at sunrise in the mountains','tent-night':'A glowing orange tent at night','monk-dochula':'A monk in red robes with blue mountains behind','dochula-walk':'A walker on the path beside the Dochu La chortens','chortens':'White and red chortens at Dochu La','prayer-flags-view':'A man in a gho looking over the valley beneath prayer flags','sunrise-chorten':'Sunrise behind a hilltop chorten above the clouds','snow-valley':'A brown valley leading to a wall of snow peaks','rhododendron':'A trail between flowering rhododendrons','cranes':'Black-necked cranes on frosted grass','clouds-sunset':'Sunset over a sea of cloud','punakha-valley':'Punakha Dzong and the river valley from above','rice-terraces':'Golden rice terraces below a village','covered-bridge':'The covered wooden bridge at Punakha Dzong','chorten-peaks':'A stone chorten with prayer flags and distant peaks','camp-snow':'A tent beside a frozen lake','gangtey-flags':'Prayer flags with a hilltop monastery village beyond','bikes-wall':'Two mountain bikes against a stone wall','cyclist-yaks':'A mountain biker passing grazing yaks','buddha-gold':'A golden Buddha statue against the sky','paro-mountains':'Paro Dzong with a mountain ridge behind','jomolhari-flags':'Prayer flags strung before a snow peak','highland-festival':'Dancers in a circle at a highland festival','harvest':'A woman carrying a sheaf of harvested rice','motorbikes-chorten':'Motorcycles parked by a white chorten'}
SIZE = {}; ALT.update(MAINALT)
import zlib
VER = {f: f + '?v=%08x' % zlib.crc32(open(os.path.join(ROOT, f), 'rb').read()) for f in ("assets/css/style.css","assets/js/site.js","assets/video/hero.mp4","assets/video/hero-small.mp4","assets/video/hero-poster.webp")}   # new address after each edit, so browsers do not show an old saved copy
_rs, _rp = open(f"{HERE}/ridge.txt").read().split("\n")      # footer skyline, made by ridge.py
SKYLINE = f'<svg class="skyline" viewBox="0 0 {_rs}" preserveAspectRatio="none" aria-hidden="true"><path d="{_rp}"/></svg>'
def img(n, small=True, eager=False, sizes="(max-width:760px) 92vw, 34vw", alt=None):
    if n not in SIZE: SIZE[n] = [Image.open(f"{ROOT}/assets/img/{n}{s}.webp").size for s in ('', '-sm')]
    (W, H), (w, hh) = SIZE[n]
    return f'<img src="assets/img/{n}-sm.webp" srcset="assets/img/{n}-sm.webp {w}w, assets/img/{n}.webp {W}w" sizes="{sizes}" width="{w}" height="{hh}" alt="{h(ALT[n] if alt is None else alt)}"{f' style="object-position:{POS[n]}"' if n in POS else ""}{" fetchpriority=high" if eager else " loading=lazy"}>'
full = lambda n, eager=False, alt=None: img(n, eager=eager, sizes="100vw", alt=alt)
btn = lambda href, t, c="": f'<a class="btn {c}" href="{href}">{t}</a>'
more = lambda href, t: f'<a class="more" href="{href}">{t} </a>'

PHONE = "+975 77399342"
ADDRESS = "Olakha, Thimphu, Bhutan<br>Post Box 1802<br>Thimphu 11001, Bhutan"
FACEBOOK = "https://www.facebook.com/profile.php?id=100093975456835"
INSTA = "https://www.instagram.com/touch_bhutan_travel/"
TRIP = "https://www.tripadvisor.com/Attraction_Review-g293845-d26733214-Reviews-Touch_Bhutan_Travel-Thimphu_Thimphu_District.html"
SOCIAL = "".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in (("Facebook",FACEBOOK),("Instagram",INSTA),("Tripadvisor",TRIP)))
NAV = [("index.html","Home"),("why-us.html","Why us"),("about-bhutan.html","About Bhutan"),("faq.html","FAQ"),("tours.html","Tours & Treks"),("flights.html","Flights"),("gallery.html","Gallery"),("blog.html","Blog"),("contact.html","Contact")]
SUB = [("cultural-tours.html","Cultural tours"),("trekking-tours.html","Trekking tours"),("festival-tours.html","Festival tours"),("special-interest-tours.html","Special interest tours"),("luxury-getaways.html","Luxury getaways"),("special-requests.html","Special requests")]
DROPS = {"tours.html":SUB,"flights.html":[("flights.html#international","International flights"),("flights.html#domestic","Domestic flights")]}
cat = lambda t: t[3] if t[3] in GN else "special"      # hiking, riding, birds and fishing all sit under special interest
def page(fn, title, desc, body, active=None, close=True, pic="tigers-nest", photos=True, say="<h2><span>Have questions?</span> <span>Message us.</span></h2>", cta=("contact.html","Contact us")):
    nav = ""
    for u, t in NAV:
        on = ' class="on" aria-current="page"' if fn == u else ' class="on"' if active == u else ''
        if u in DROPS:
            subs = "".join(f'<a href="{a}"{" aria-current=page" if fn == a else ""}>{n}</a>' for a, n in DROPS[u])
            nav += f'<div class="drop"><a class="top{" on" if (active or fn)==u else ""}" href="{u}">{h(t)}</a><div>{subs}</div></div>'
        else: nav += f'<a href="{u}"{on}>{t}</a>'
    # closing scene: the photo rises out of the paper behind the words and runs into the footer's ridge. photos=False leaves the message and button only.
    sky = "phobjikha" if pic == "clouds-sunset" else "clouds-sunset"
    view = f'<figure>{img(sky,sizes="100vw",alt="")}</figure>' if photos else ""
    cl = f'''<section class="bye{"" if photos else " plain"}">{view}<div class="wrap">{say}{btn(*cta)}</div></section>''' if close else ""
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(title)}</title><meta name="description" content="{h(desc)}">
<link rel="canonical" href="https://touchbhutantravel.com/{'' if fn=='index.html' else fn}">
<meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}"><meta property="og:image" content="https://touchbhutantravel.com/assets/img/{pic}.webp"><meta property="og:type" content="website"><meta name="theme-color" content="#eadecf">
<link rel="icon" href="assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;500&family=Nunito+Sans:opsz,wght@6..12,300..700&display=swap">
<link rel="stylesheet" href="{VER["assets/css/style.css"]}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="head"><div class="wrap">
<a class="brand" href="index.html" aria-label="Touch Bhutan Travel, home"><img class="m" src="assets/img/mark-ink.png" width="750" height="406" alt=""><span><img class="w" src="assets/img/wordmark-ink.png" width="640" height="49" alt=""><img class="t" src="assets/img/tagline-ink.png" width="520" height="23" alt=""></span></a>
<button class="burger" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">{nav}</nav>
<div class="lang notranslate" translate="no"><button type="button" class="langb" aria-label="Language, EN" aria-expanded="false" aria-controls="langp"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><circle cx="12" cy="12" r="9.500"/><path d="M2.500 12h19M12 2.500c3 3 4 6 4 9.500s-1 6.500-4 9.500c-3-3-4-6-4-9.500s1-6.500 4-9.500z"/></svg><span>EN</span></button>
<div class="langp" id="langp" hidden><p class="langt">Choose a language</p><div id="gt"></div><p class="langs" role="status"></p><button type="button" class="langx" hidden>Back to English</button></div></div>
</div></header>
<main id="main">
{body}
{cl}
</main>
<footer class="foot">{SKYLINE}<div class="wrap"><div class="fgrid">
<div><img class="logo" src="assets/img/logo-white.png" width="640" height="416" loading="lazy" alt="Touch Bhutan Travel. Touch the untouched."><p class="tc"><a href="terms.html">Terms and conditions</a></p></div>
<div><h3>Menu</h3><ul>{"".join(f'<li><a href="{u}">{h(t)}</a></li>' for u,t in NAV)}</ul></div>
<div><h3>Tours & Treks</h3><ul>{"".join(f'<li><a href="{u}">{t}</a></li>' for u,t in SUB)}</ul></div>
<div><h3>Contact</h3><p><a class="mail" href="mailto:{MAIL}">{MAIL}</a></p><p>Tel and WhatsApp: <a href="tel:{PHONE.replace(" ","")}">{PHONE}</a></p><p>{ADDRESS}</p><p class="social">{SOCIAL}</p></div>
</div><div class="base"><span>© 2026 Touch Bhutan Travel</span><span>Website designed and developed by <a href="https://abit.bt/" target="_blank" rel="noopener">aBit Private Limited</a></span></div></div></footer>
<script src="{VER["assets/js/site.js"]}"></script>
</body></html>'''
    open(os.path.join(ROOT, fn), 'w', encoding='utf-8', newline='\n').write(html)

# the photo at the top of every inner page: one title and nothing else. at = which part of the photo to keep in view
def hero(n, title, at="50% 50%"):
    return f'<section class="hero-photo inner" style="--at:{at}">{full(n,True,"")}<div class="wrap"><h1>{h(title)}</h1></div></section>'

# ---------- read the tour documents ----------
DAY = re.compile(r'^(?:\(Option\)\s*)?Day\s*(\d+)(?:\s*[–-]\s*DAY\s*(\d+))?\s*(?:/\s*\d+\w*\s*-?\s*(?:Dec|Oct|Nov))?\s*[:–-]*\s*(.*)$', re.I)
DROP = re.compile(r'^Read (?:less|more)$|^\+$|Bottom of Form|TASHIDELEK|End of Tour|^\(Option\)$|^Itinerary$', re.I)
SMALL = {'to','via','and','in','the','of','la','from','then','at','en','route','over','with'}
def fix(s):
    for a, b in [('Tigers Nest',"Tiger's Nest"),('Tiger’s Nest',"Tiger's Nest"),('Tiger’s nest',"Tiger's Nest"),('TIGER NEST',"Tiger's Nest"),('iconic tiger nest',"the iconic Tiger's Nest"),('Our Bhutan agent will','We will'),('guide and driver from our Bhutan agency','guide and driver'),('You’ll be pickup','You’ll be picked up'),('Tenzeling','Tenzinling'),('Hotel Phobjikha Hotel','Hotel Phobjikha'),('Hotel in The Pema','The Pema'),('m\\ Descent','m, Descent'),('km - Elevation','km, Elevation'),('Trashigang | Day ride Rangjung','Trashigang'),('beetle nut','betel nut'),('Phunaka','Punakha'),('Trashgang','Trashigang'),('Trashgeach','Trashigang'),('Himalyan','Himalayan'),('Bhutans ','Bhutan’s '),('crossing my first bridge','crossing the first bridge'),('a quite and comfortable','a quiet and comfortable'),('Switzerland\'','Switzerland\''),('Beast Season','Best season'),('a better lamp','a butter lamp'),('we wil ','we will '),('Tsojo to Has ','Tsojo to Haa '),('Bumtrhang','Bumthang'),('Pangpang','Panbang'),('Pangbang','Panbang'),('DecTrashigang','Trashigang'),('Law collage','Law College'),('CHENDERJI','CHENDEBJI'),('Overnight: Overnight','Overnight'),('Tagchok','Tamchog'),('Top of Form',''),('smilar','similar'),('or ssimilar','or similar'),('Phobjikhaor similar(','Phobjikha or similar ('),('similar(','similar ('),('Tashinamgay','Tashi Namgay'),('Tashi namgay','Tashi Namgay'),('Tashi Nmagay','Tashi Namgay'),('Norkhil boutique l','Norkhil Boutique'),('Norkhil boutique','Norkhil Boutique'),('Risum or','Rigsum or'),('(2,00m)','(2,000m)'),('town(2,300m)','town (2,300m)'),('to jangothan','to Jangothang'),('Jangothangg','Jangothang'),('at jangothang','at Jangothang'),('(9,12160ft)','(9,121ft)'),(', camp alt m',''),('| camp alt m',''),('Hotel phobjikha','Hotel Phobjikha'),('Dochu la','Dochu La'),('wangdue','Wangdue'),('Hotel in Norkhil','Norkhil'),("Phobjikha and Haa valley'",'Phobjikha and Haa valleys.')]: s = s.replace(a, b)
    return s.strip()
def nice(t):
    t = fix(re.sub(r'^DAY 14:\s*', '', t)).strip(' -–:|/;')
    if sum(c.isupper() for c in t) > .6 * max(1, sum(c.isalpha() for c in t)):
        t = ' '.join(w.lower() if w.lower() in SMALL and i else w.capitalize() for i, w in enumerate(t.split()))
        t = t.replace('Pre-expedition','Pre-Expedition').replace('Chele-la','Chele-La').replace('(over','(Over')
    t = re.sub(r'\s*[-–|]\s+|\s+[-–|]\s*', ' – ', t).replace(' – Transfer Hotel','').replace('Trogan','Trogon').replace('to HAA','to Haa')
    t = re.sub(r'\s*\(?([\d.]+) hours?( drive)?,? which includes stopping at.*', r' (\1 hours\2, which includes stopping at Dochu La to take in the view of the Himalayas)', t, flags=re.I)
    return t[:1].upper() + t[1:]
CUT = {}
def parse(fn, slug):
    raw = re.sub('[\u200b\ufeff\ufe0f\u200d]', '', open(f"{HERE}/content/{fn}.txt", encoding='utf-8').read()).split('\n')
    pre, days, tail, stop = [], [], [], False
    for ln in raw:
        ln = ln.strip()
        if not ln or DROP.search(ln): continue
        ln = re.sub(r'^\(0ption\)', '(Option)', ln)
        if START.match(ln) or re.match(r'(PRICE INCLUSION|Free time to relax$)', ln): stop = True
        if stop: tail.append(ln); continue
        o = re.match(r'\(Option\)\s+(?!Day\b)(.+)', ln, re.I)                           # an extra ride offered on the same day
        if o and days: days.append(dict(n=days[-1]['n'], opt=True, t=nice(o[1]), b=[])); continue
        m = DAY.match(ln)
        if m and (len(ln) < 170):
            opt = ln.lower().startswith('(option'); n = m[1] + (f"–{m[2]}" if m[2] else '')
            days.append(dict(n=n, opt=opt, t=nice(m[3]), b=[]))
        elif days: days[-1]['b'].append(fix(ln))
        else: pre.append(fix(ln))
    if slug == '7-day-cultural-tour':                                                 # part of day 1 was pasted again at the end of day 4
        for d in days:
            if d['n'] == '4': d['b'] = [l.split(' We will immediately head off to Thimphu')[0] for l in d['b']]
    out = []
    for d in days:
        if out and out[-1]['n'] == d['n'] and out[-1]['t'] == d['t'] and not d['opt']: continue      # repeated day in the source
        out.append(d)
    if slug == 'wanderlust-bhutan':                                                   # a second tour's heading sits inside day 5
        for d in out:
            for i, l in enumerate(d['b']):
                if l.startswith('Snow Leopard Trek'): CUT[slug] = d['b'][i:]; d['b'] = d['b'][:i]; break
    for d in out:
        sub, meta, ps, night = '', [], [], ''
        for l in d['b']:
            m = re.search(r'\s*Overnight(?:\s*:|\s+in\b(?=[^.]{0,60}$))\s*(.{0,90})$', l)
            if m: night = m[1].strip(' .'); l = l[:m.start()].strip()
            if not l: continue
            if re.search(r'\|', l) and re.search(r'\d', l) and len(l) < 260 or re.match(r'(\(?Distance:|Altitude:|Activity:|Ride \d|camp alt)', l, re.I) and len(l) < 170: meta += [m for m in [re.sub(r'\s*\|\s*(\|\s*)*', ', ', l.strip('() ')).strip(', ')] if not any(m in x for x in meta)]
            elif not sub and not ps and len(l) < 110 and not l.endswith('.'): sub = l.strip('()')
            else: ps.append(l)
        if ps and sub and ps[0].startswith(sub): sub = ''
        meta = [m + ')' if m.count('(') > m.count(')') else m for m in meta]
        d.update(sub=sub, meta=meta, ps=ps, night=night)
    intro = [p for p in pre if (len(p) > 125 or p.startswith('Now, back')) and 'Altitude Trekked' not in p and 'you can refer to the map' not in p]
    seen = set(); intro = [p for p in intro if not (p[:60] in seen or seen.add(p[:60]))]       # a paragraph written twice
    return intro, pre, out

INC = ["Sustainable Development Fee, government taxes and visa fee","3-star hotels approved by the Department of Tourism, or village homestays","Three meals a day","Licensed English-speaking guide","Private vehicle with an experienced driver","Entry fees to all sites","Tea, snacks and bottled water"]
EXC = ["Flights to and from Bhutan (we can book them at no extra charge)","Travel insurance and medical expenses","Alcoholic and soft drinks","Laundry, calls and personal shopping","Tips for your guide and driver"]
TINC = INC[:1]+["3-star hotels before and after the trek","Tents, mattresses, dining, kitchen and toilet tents","Trekking chef and assistants, three meals a day with snacks and tea","Pack horses for equipment and luggage","English-speaking guide, permits and entrance fees","First aid kit with oxygen canisters"]
TEXC = ["Flights","Travel insurance","Sleeping bag and personal trekking gear","Laundry, phone and internet","Personal snacks and drinks","Tips for staff"]
RINC = INC[:4]+["Support vehicle and experienced driver","Entry fees and road permits","Bike mechanic with daily service","Fruit and refreshments on the ride"]
REXC = ["Flights","Travel insurance","Bike rental","Alcoholic drinks","Hot stone bath","Tips for guide, driver and mechanic"]
ul = lambda xs: "<ul>" + "".join(f"<li>{h(x)}</li>" for x in xs) + "</ul>"

usd = lambda n: f"US${n:,}"
front = lambda s: PRICES[s][1][1] if s in PRICES else None      # the price shown on cards and beside each tour: always the second one, for 2 travellers
def ptable(s):
    kids = any(r[2] for r in PRICES[s])
    return f'<table class="ptab"><thead><tr><th scope="col">Group</th><th scope="col">Adult</th>{"<th scope=col>Child under 12</th>" if kids else ""}</tr></thead><tbody>' + "".join(f'<tr><th scope="row">{h(a)}</th><td>{usd(b)}</td>{f"<td>{usd(c) if c else chr(8211)}</td>" if kids else ""}</tr>' for a, b, c in PRICES[s]) + '</tbody></table>'

def tcard(t, extra=False, filt=True):
    f, s, title, g, d, lv, sea, blurb, main, card, gal = t
    return f'<a class="tcard" href="{s}.html"{f" data-k={cat(t)}" if filt else ""}{" data-extra=1" if extra else ""}>{img(card)}<div><h3>{h(title)}</h3><p>{h(blurb)}</p><p class="row"><span>{d} days{f", from {usd(front(s))}" if front(s) else ""}</span><span class="btn">View tour</span></p></div></a>'
tabs = lambda first: f'<div class="tabs" role="group" aria-label="Filter tours"><button data-k="all" aria-pressed="true">{first}</button>' + "".join(f'<button data-k="{k}" aria-pressed="false">{h(n)}</button>' for k, n in GROUPS) + '</div>'

def pic(n, a, kind=''):                              # a photo from photos.txt
    w, hh = Image.open(f"{ROOT}/assets/img/photos/{n}.webp").size
    return f'<img{f" data-k={kind}" if kind else ""} src="assets/img/photos/{n}.webp" width="{w}" height="{hh}" loading="lazy" alt="{h(a)}">'
def docpics(s):
    if s not in DOCPICS: return ""
    o = ""
    for n, a in DOCPICS[s]:
        w, hh = Image.open(f"{ROOT}/assets/img/docs/{n}.webp").size; o += f'<img src="assets/img/docs/{n}.webp" width="{w}" height="{hh}" loading="lazy" alt="{h(a)}">'
    return f'<div class="wrap wall docwall">{o}</div>'
exec(open(os.path.join(HERE, 'pages.py'), encoding='utf-8').read())
exec(open(os.path.join(HERE, 'tourpage.py'), encoding='utf-8').read())      # the tour pages
