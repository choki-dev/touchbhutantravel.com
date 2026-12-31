"""Reads the end of each tour document: prices, what is included, packing information and reviews.
A document has these parts once it contains a line starting "1.Tour pricing". Tours without that line keep their older details."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
START = re.compile(r"^\d\.\s*Tour pricing", re.I)
# slips in the documents that would mislead a reader: what is written -> what is shown
SLIPS = [("-15°C (-1°F)", "-15°C (5°F)"), ("-15°C (-1°F", "-15°C (5°F"), ("jhomolhari Trek", "Jomolhari Trek"), ("Dinning tents", "Dining tents"), ("*Suns cream sp50+", "* Sun cream SPF 50+"), ("Druk path Trek", "Druk Path Trek"), ("acclimatization", "acclimatisation"), ("Riverrafting", "River rafting"), ("Jeanette. V (USA)", "Jeanette V. (USA)"), ("Bruce nation", "Bruce Nation"), ("David – M, USA", "David M, USA")]
PLACES = "Singapore|Australia|Thailand|USA|U\\.K|uk|United Kingdom|Canada|Malaysia|Melbourne|Switzerland|India|Indonesia|Germany|New Zealand|Netherlands|Bhutan|los angeles"
SIGN = re.compile(rf"^(.*?[.!?…”\")])[\s\-–]*([A-Z][\w. ]{{1,20}}?(?: ?– ?M)?)[\s,.\-–]*\(?\s*({PLACES})\s*\)?\s*$", re.S)
LAND = {"uk": "United Kingdom", "U.K": "United Kingdom", "Melbourne": "Melbourne, Australia", "los angeles": "Los Angeles, USA"}
# the same review stands under two names in the documents, so it is left out until the right name is known
UNSURE = ("Bhutan is a wonderful, magical country. If you are considering", "I highly recommend Lekie as guide", "I highly recommend Touch bhutan as guide")
SIGN2 = re.compile(rf"^(.*\S)\s+[-–]\s+([A-Z][\w. ]{{1,20}}?)[\s,]*\(({PLACES})\)\s*$", re.S)   # no full stop before the name
def lines(fn):
    t = re.sub("[\u200b\ufeff\ufe0f\u200d\u2060]", "", open(f"{HERE}/content/{fn}.txt", encoding="utf-8").read())
    for a, b in SLIPS: t = t.replace(a, b)
    t = re.sub(r"(?<![\d°C])[-‐‑](?=\d+\s?°)", "−", t)                                  # a true minus sign, easier to see than a hyphen
    return [re.sub(r"\s+", " ", l).strip() for l in t.split("\n") if l.strip()]
def tidy(x, nights, birds):
    x = x.rstrip(" ,.")
    if re.search(r"sustainable development f", x, re.I): return "Sustainable development fee, which supports infrastructure, free education, conservation and free medical services in Bhutan" if "goes to" in x else "Sustainable development fee"
    if re.match(r"\$?\d* ?USD \(Single|Single occupancy", x, re.I) or x.startswith("$"): return "Single occupancy room"
    if x.startswith("Government levy"): return "Government levy of US$100 per person per day, taxes and visa fee"
    if "birding guide" in x and not birds: return "Licensed English-speaking culture guide"
    x = x.replace("accommodation is available on request and at an additional charge)", "accommodation (available on request and at an additional charge)").replace("3-star hotels or 4-star and 5-star accommodation (available", "3-star hotels (4-star and 5-star available").replace("(please see below)", "(see the packing information)").replace("3-4star hotel", "3 to 4-star hotels").replace("(B/L/D)", "(breakfast, lunch and dinner)").replace("Royal E- Himalayan 450c", "Royal Enfield Himalayan 450")
    return x[:1].upper() + x[1:]
def info(L, pack):                                   # headings, bullet lists and paragraphs, in the order they were written
    out, cur, lead = [], None, False
    for l in L:
        if re.search(r"Experience Bhutan with Touch Bhutan Travel\.?$|^Essential Information & Packing List$", l, re.I): continue
        m = re.match(r"\d+\.\s*([A-Z].{2,70})$", l); head = m[1] if m else l if re.match(r"How do I prepare|Essential Packing list", l) else None
        if head: cur = [head.rstrip("? ") + ("?" if head.rstrip().endswith("?") else ""), []]; out.append(cur); lead = False; continue
        if not cur: cur = ["Before you go", []]; out.append(cur)
        B = cur[1]; star = l.startswith("*"); t = l.lstrip("* ")
        item = star or (not pack and (lead and len(l) < 150 or len(l) < 62 and not re.search(r"[.:!]$|\((?:March|June|September|December) to", l))) or cur[0].startswith("Essential Packing")
        if pack and not star and not l.endswith((".", ":", "!")) and len(l) < 45: B.append(("h", l)); continue
        if item and not star and not cur[0].startswith("Essential Packing") and l.startswith(("Rental charges", "If you", "Early check-in", "Although", "Please")): item = False
        if item: B[-1][1].append(t) if B and B[-1][0] == "ul" else B.append(("ul", [t]))
        elif l.endswith(":") and len(l) < 22: B.append(("h", l.rstrip(":")))
        else: B.append(("p", t))
        lead = l.endswith(":") or (lead and (item or not pack))
    return out
def reviews(L):
    out, buf = [], []
    for l in L:
        if re.match(r"\d?\.? ?(Photos?|Gall[ea]r?y|Gallary)\b", l, re.I): break
        l = re.sub("[⭐❤]", "", l); l = re.sub(r"^\d\.\s*(?=\D)|^Review \d: ", "", l.strip()).strip("⁠ ")
        if not l: continue
        buf.append(l); m = SIGN.match(" ".join(buf)) or SIGN2.match(" ".join(buf))
        if m or re.search(r"\(Val Singapore\)$", l):
            t, who, land = m.groups() if m else (" ".join(buf)[:-len("(Val Singapore)")], "Val", "Singapore")
            t = re.sub(r"^\(5/5\) — ", "", t.strip(" -–")).strip('"“” '); t = re.sub(r"[\s\-–]*Recommended$", " Recommended.", t)
            t = {"aving": "Having ", "read ": "I read ", "signe": "I signe"}.get(t[:5], t[:5]) + t[5:]
            if not t.startswith(UNSURE): out.append((t[:1].upper() + t[1:], who.strip(" .") + ("." if who.strip().endswith(("M", "L")) and " " in who else ""), LAND.get(land, land)))
            buf = []
    return out, " ".join(buf)
def details(fn, days):
    L = lines(fn); a = next((i for i, l in enumerate(L) if START.match(l)), None)
    if a is None: return None
    L = L[a+1:]; r = next(i for i, l in enumerate(L) if re.match(r"(\d\.\s*)?RE[IV]+EW\s*$", l, re.I)); f = next(i for i, l in enumerate(L) if re.search(r"(information.*packing list|Trekking information)", l, re.I))
    prices, single = [], None
    for i, l in enumerate(L[:f]):
        m = re.match(r"(\d+)(?:\s*-\s*(\d+))?\s*pax(\s*above)?", l, re.I); c = re.search(r"\$([\d,]+)", l)
        if m: prices.append((("1 traveller" if m[1] == "1" else f"{m[1]} to {m[2]} travellers" if m[2] else f"{m[1]} or more travellers"), int(re.search(r"\$([\d,]+)", L[i+1])[1].replace(",", "")), None))
        elif l.startswith("NOTE") and c: single = int(c[1].replace(",", ""))
    if any(l == "Cost exclusion" for l in L[:f]): i = L.index("Cost exclusion") + 1; j = L.index("Travel Insurance"); inc, exc = L[i:j], L[j:f]
    else:
        i = next(k for k, l in enumerate(L) if re.match(r"what.s included", l, re.I)); j = next(k for k, l in enumerate(L) if re.match(r"what.s not included", l, re.I)); inc, exc = L[i+1:j], L[j+1:f]
    birds = fn == "Bird Watching"; inc, exc = ([tidy(x, days-1, birds) for x in X] for X in (inc, exc))
    exc = [x for x in dict.fromkeys(exc) if not (x == "Tips" and "Tips for staff" in exc)]
    body = [l.replace("7-day cultural journey", f"{days}-day cultural journey").replace("your seven-day journey", "your journey") for l in L[f+1:r]]
    if fn == "Nub Tshonapata Trek": body = [l.replace("Druk Path Trek", "Nub Tshonapata Trek") for l in body]
    rev, left = reviews(L[r+1:])
    return dict(prices=prices, single=single, inc=list(dict.fromkeys(inc)), exc=exc, info=info(body, any(l.startswith("*") for l in body)), reviews=rev, left=left)
