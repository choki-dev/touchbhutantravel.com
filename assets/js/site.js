/* ---- Your contact details: change these two lines only ---- */
const EMAIL = "hello@touchbhutantravel.com";
const WHATSAPP = "";   // e.g. "97517123456" (country code, no + or spaces). Leave empty to hide the WhatsApp button.
/* ----------------------------------------------------------- */

const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

const burger = $(".burger"), nav = $(".nav");
burger.addEventListener("click", () => {
  const open = nav.classList.toggle("open");
  burger.setAttribute("aria-expanded", open); burger.textContent = open ? "Close" : "Menu";
});

if (WHATSAPP) {
  const a = Object.assign(document.createElement("a"), { className: "wa", href: `https://wa.me/${WHATSAPP}`, textContent: "WhatsApp us" });
  document.body.append(a);
}

/* languages: Google Translate is only loaded once a visitor opens the language menu, or has already chosen a language */
const lang = $(".lang"), langb = $(".langb"), langp = $(".langp"), said = $(".langs"), chosen = () => /(?:^|; )googtrans=\/[^/]+\/(?!en(?:;|$))[^;]+/.test(document.cookie);
/* English names are kept before anything is translated: the flight maps and the enquiry email need them */
$$("option, tbody tr").forEach(e => e.dataset.en = (e.cells ? e.cells[0] : e).textContent);
let asked = false;
const translator = () => {
  if (asked) return; asked = true; said.textContent = "Loading languages…";
  const fail = () => { if ($(".goog-te-combo")) return; asked = false; said.textContent = "Translation could not be loaded. Please check your connection and try again."; };
  window.googleTranslateElementInit = () => {
    new google.translate.TranslateElement({ pageLanguage: "en", autoDisplay: false }, "gt");
    let n = 0; const wait = setInterval(() => {
      const s = $(".goog-te-combo"); if ((!s || s.options.length < 2) && n++ < 60) return;
      clearInterval(wait); if (!s) return fail();
      s.setAttribute("aria-label", "Choose a language"); said.textContent = "Automatic translation by Google.";
      s.addEventListener("change", () => $(".langx").hidden = false);
    }, 150);
  };
  document.head.append(Object.assign(document.createElement("script"), { src: "https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit", onerror: fail }));
};
const langs = open => { langp.hidden = !open; langb.setAttribute("aria-expanded", open); if (open) { translator(); if (nav.classList.contains("open")) burger.click(); } };
langb.addEventListener("click", () => langs(langp.hidden));
/* the button shows the short name of the language in use: EN, FR, ZH */
const short = code => { const c = (code || "en").split("-")[0].toUpperCase(); $("span", langb).textContent = c; langb.setAttribute("aria-label", "Language, " + c); };
short((document.cookie.match(/(?:^|; )googtrans=\/[^/]+\/([^;]+)/) || [])[1]);
langp.addEventListener("change", e => { if (e.target.matches("select")) short(e.target.value); });
burger.addEventListener("click", () => { if (nav.classList.contains("open")) langs(false); });
document.addEventListener("click", e => { if (!lang.contains(e.target)) langs(false); });
lang.addEventListener("keydown", e => { if (e.key === "Escape" && !langp.hidden) { langs(false); langb.focus(); } });
$(".langx").addEventListener("click", () => {
  const parts = location.hostname.split("."), gone = "googtrans=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/";
  document.cookie = gone; parts.forEach((_, i) => { const d = parts.slice(i).join("."); document.cookie = `${gone}; domain=${d}`; document.cookie = `${gone}; domain=.${d}`; });
  location.reload();
});
if (chosen()) { $(".langx").hidden = false; translator(); }

/* homepage film: visitors can pause it, and it stays still for people who ask their device for less motion */
const film = $(".hero video"), vid = $(".vid");
if (film) {
  const label = () => vid.textContent = film.paused ? "Play video" : "Pause video";
  film.addEventListener("play", label); film.addEventListener("pause", label);
  vid.addEventListener("click", () => film.paused ? film.play() : film.pause());
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) { film.removeAttribute("autoplay"); film.pause(); }
  label();
}

/* tour filters; tours.html#trek opens with that group selected */
const tabs = $$(".tabs:not(.air) button");
if (tabs.length) {
  const show = k => {
    tabs.forEach(b => b.setAttribute("aria-pressed", b.dataset.k === k));
    let n = 0;
    $$(".tcard[data-k], .wall [data-k]").forEach(c => { const hit = k === "all" ? (!c.dataset.extra) : c.dataset.k === k; c.hidden = !hit; if (hit) n++; });
    const c = $("#count"); if (c) c.textContent = `${n} ${n === 1 ? "tour" : "tours"}`;
  };
  tabs.forEach(b => b.addEventListener("click", () => { show(b.dataset.k); if ($("#count")) history.replaceState(null, "", b.dataset.k === "all" ? location.pathname : "#" + b.dataset.k); }));
  const fromHash = () => { const k = location.hash.slice(1); show(tabs.some(b => b.dataset.k === k) ? k : "all"); };
  fromHash(); if ($("#count")) addEventListener("hashchange", fromHash);
}

/* flights page: choosing an airport on a map keeps only its route and marks its line in the table */
const trace = (sec, city) => {
  $("svg", $(".airmap", sec)).classList.toggle("traced", !!city);
  $$(".airmap [data-to]", sec).forEach(p => p.classList.toggle("hit", !!city && p.dataset.to.split("|").includes(city)));
  $$(".spot[data-city]", sec).forEach(g => { const on = g.dataset.city === city; g.classList.toggle("hit", on); g.setAttribute("aria-pressed", on); });
  $$("tbody tr", sec).forEach(r => r.classList.toggle("hit", !!city && r.dataset.en === city));
};
/* international map and list: pointing to a city traces its route, a click or tap keeps it */
const intl = $("#international");
if (intl) {
  let kept = ""; const keep = city => { kept = kept === city ? "" : city; trace(intl, kept); };
  const hover = (el, city) => { el.addEventListener("pointerenter", e => { if (e.pointerType === "mouse") trace(intl, city); }); el.addEventListener("pointerleave", e => { if (e.pointerType === "mouse") trace(intl, kept); }); };
  $$("tbody tr", intl).forEach(r => { hover(r, r.dataset.en); $(".city", r).addEventListener("click", () => keep(r.dataset.en)); });
  $$(".spot[data-city]", intl).forEach(g => {
    hover(g, g.dataset.city); g.addEventListener("click", () => keep(g.dataset.city));
    g.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); keep(g.dataset.city); } });
  });
  /* show the routes of one airline */
  $$(".tabs.air button").forEach((b, _, all) => b.addEventListener("click", () => {
    all.forEach(x => x.setAttribute("aria-pressed", x === b)); intl.dataset.show = b.dataset.air; kept = ""; trace(intl, "");
  }));
}
/* flights page, map of Bhutan: a card opens beside a place when it is pointed to; a click or tap keeps it open */
const pop = $(".pop");
if (pop) {
  const stage = pop.parentElement, sec = stage.closest("section"); let kept = null, timer;
  const shut = () => { clearTimeout(timer); kept = null; pop.hidden = true; trace(sec, ""); $$(".spot", sec).forEach(g => g.classList.remove("open")); };
  const open = g => {
    clearTimeout(timer); const city = g.dataset.city;
    $$("[data-for]", pop).forEach(d => d.hidden = d.dataset.for !== city); pop.hidden = false;
    trace(sec, city === "Paro" ? "" : city); $$(".spot", sec).forEach(x => x.classList.toggle("open", x === g));
    const s = stage.getBoundingClientRect(), d = $(".dot", g).getBoundingClientRect(), w = pop.offsetWidth, h = pop.offsetHeight, x = d.left + d.width / 2 - s.left, y = d.top + d.height / 2 - s.top, gap = d.width / 2 + 14, side = Math.max(gap, $("text", g).getBoundingClientRect().width / 2 + 10);
    const beside = x + side + w <= s.width ? x + side : x - side - w >= 0 ? x - side - w : null;
    pop.style.left = `${beside ?? Math.max(0, Math.min(x - w / 2, s.width - w))}px`;
    pop.style.top = `${beside === null ? (y - gap - h >= 0 ? y - gap - h : y + gap) : Math.max(0, Math.min(y - h * .78, s.height - h))}px`;
  };
  const leave = () => { clearTimeout(timer); timer = setTimeout(() => kept ? open(kept) : shut(), 220); };
  $$(".spot[data-city]", stage).forEach(g => {
    const go = () => { if (kept === g) shut(); else { open(g); kept = g; } };
    g.addEventListener("pointerenter", e => { if (e.pointerType === "mouse") open(g); });
    g.addEventListener("pointerleave", e => { if (e.pointerType === "mouse") leave(); });
    g.addEventListener("click", go);
    g.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
  });
  pop.addEventListener("pointerenter", () => clearTimeout(timer)); pop.addEventListener("pointerleave", e => { if (e.pointerType === "mouse") leave(); });
  $("button", pop).addEventListener("click", shut);
  document.addEventListener("keydown", e => { if (e.key === "Escape" && !pop.hidden) shut(); });
  document.addEventListener("click", e => { if (kept && !e.target.closest(".pop, .spot")) shut(); });
  $(".airmap", stage).addEventListener("scroll", () => { if (!pop.hidden) shut(); }, { passive: true });
}
/* on a phone the map is wider than the screen: start with Paro in the middle */
$$(".airmap").forEach(m => { const p = $(".home .dot", m).getBoundingClientRect(), b = m.getBoundingClientRect(); m.scrollLeft = p.left - b.left - b.width / 2; });
/* choosing a page section from the phone menu closes the menu */
$$('.nav a[href*="#"]').forEach(a => a.addEventListener("click", () => { if (nav.classList.contains("open")) burger.click(); }));

const exp = $(".expand");
if (exp) exp.addEventListener("click", () => {
  const d = $$(".days details"), open = d.some(x => !x.open);
  d.forEach(x => x.open = open); exp.textContent = open ? "Close all days" : "Open all days";
});

/* homepage gallery: one dot for each screenful of photos */
const strip = $(".strip"), dots = $(".dots");
if (strip) {
  const at = () => strip.scrollLeft + strip.clientWidth >= strip.scrollWidth - 4 ? dots.children.length - 1 : Math.round(strip.scrollLeft / strip.clientWidth);
  const mark = () => [...dots.children].forEach((b, i) => i === at() ? b.setAttribute("aria-current", "true") : b.removeAttribute("aria-current"));
  const make = () => {
    const n = Math.ceil(strip.scrollWidth / strip.clientWidth - .05);
    if (n !== dots.children.length) dots.replaceChildren(...Array.from({ length: n }, (_, i) => {
      const b = Object.assign(document.createElement("button"), { type: "button" }); b.setAttribute("aria-label", `Photos, page ${i + 1} of ${n}`);
      b.addEventListener("click", () => strip.scrollTo({ left: i * strip.clientWidth, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" })); return b;
    }));
    mark();
  };
  strip.addEventListener("scroll", mark, { passive: true }); addEventListener("resize", make); make();

  /* slides on by one photo every 4 seconds, then returns to the first; waits while someone is using it or it is off screen */
  const still = matchMedia("(prefers-reduced-motion: reduce)");
  let seen = false, hover = false, touched = 0;
  const box = strip.parentElement;
  new IntersectionObserver(e => seen = e[0].isIntersecting, { threshold: .4 }).observe(strip);
  strip.addEventListener("pointerenter", e => { if (e.pointerType === "mouse") hover = true; });
  strip.addEventListener("pointerleave", () => hover = false);
  ["pointerdown", "wheel", "touchmove", "keydown"].forEach(t => box.addEventListener(t, () => touched = Date.now(), { passive: true }));
  setInterval(() => {
    if (still.matches || !seen || hover || document.hidden || strip.matches(":focus-visible") || Date.now() - touched < 6000) return;
    const step = strip.children[0].offsetWidth, end = strip.scrollLeft + strip.clientWidth >= strip.scrollWidth - 4;
    strip.scrollTo({ left: end ? 0 : (Math.round(strip.scrollLeft / step) + 1) * step, behavior: "smooth" });
  }, 4000);
}

/* enquiry form: writes the email for the visitor, who sends it from their own mail app */
const form = $("#enquiry");
if (form) {
  const t = new URLSearchParams(location.search).get("tour");
  if (t && [...form.tour.options].some(o => o.value === t)) form.tour.value = t;
  const fest = (new URLSearchParams(location.search).get("festival") || "").replace(/[^A-Za-z ]/g, "").slice(0, 60);      // from the festival calendar
  if (fest) form.message.value = `We would like to attend: ${fest}\n`;
  const now = new Date(); form.arrival.min = new Date(now - now.getTimezoneOffset() * 6e4).toISOString().slice(0, 10);
  const compose = () => {
    const f = form.elements, tour = f.tour.selectedOptions[0].dataset.en;
    const likes = $$("input[name=likes]:checked", form).map(i => i.value).join(", ");
    const rows = [["Name", `${f.first.value} ${f.last.value}`.trim()], ["Email", f.email.value], ["Phone or WhatsApp", f.phone.value],
      ["Tour", tour], ["Arrival date", f.arrival.value], ["Nights", f.nights.value], ["Adults", f.adults.value], ["Children", f.children.value], ["Stay", f.stay.value], ["Interests", likes]];
    return { subject: `Trip enquiry: ${tour}`, body: [...rows.filter(r => r[1]).map(r => r.join(": ")), "", f.message.value].join("\n") };
  };
  form.addEventListener("submit", e => {
    e.preventDefault(); const m = compose();
    location.href = `mailto:${EMAIL}?subject=${encodeURIComponent(m.subject)}&body=${encodeURIComponent(m.body)}`;
    $(".status").textContent = `Your email app should now show your message. Press send there to reach us. If nothing opened, copy the message and email it to ${EMAIL}.`;
    $("#copy").hidden = false;
  });
  $("#copy").addEventListener("click", async () => {
    const m = compose();
    try { await navigator.clipboard.writeText(`${m.subject}\n\n${m.body}`); $(".status").textContent = `Message copied. Paste it into an email to ${EMAIL}.`; }
    catch { $(".status").textContent = `Copying was blocked by your browser. Please email ${EMAIL} directly.`; }
  });
}

/* tour pages */
const folder = $(".folder"), itin = $("#itinerary");
if (folder) {
  const links = $$("a", folder), panes = links.map(a => $(a.hash)), tour = $(".tour"), head = $(".head");
  const bar = () => tour.style.setProperty("--bar", `${getComputedStyle(head).position === "sticky" ? head.offsetHeight : 0}px`);
  bar(); addEventListener("resize", bar);
  /* one part at a time: a tab, a Next button or an address such as #price opens its part */
  const box = $(".tmain"); let now = 0;
  const open = (i, move) => {
    now = i; panes.forEach((p, n) => p.hidden = n !== i);
    links.forEach((a, n) => { a.setAttribute("aria-selected", n === i); a.tabIndex = n === i ? 0 : -1; });
    folder.scrollLeft = links[i].offsetLeft - (folder.clientWidth - links[i].offsetWidth) / 2;
    const top = box.getBoundingClientRect().top + scrollY - parseFloat(tour.style.getPropertyValue("--bar"));
    if (move && (scrollY > top || move === "go")) scrollTo({ top, behavior: "instant" });
  };
  const pick = (i, move) => { open(i, move); history.replaceState(null, "", links[i].hash); };
  box.classList.add("tabbed"); folder.setAttribute("role", "tablist");
  links.forEach((a, i) => {
    a.setAttribute("role", "tab"); a.id = `tab-${panes[i].id}`; a.setAttribute("aria-controls", panes[i].id);
    panes[i].setAttribute("role", "tabpanel"); panes[i].setAttribute("aria-labelledby", a.id);
    a.addEventListener("keydown", e => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); pick((i + d + links.length) % links.length, true); links[now].focus({ preventScroll: true }); } });
    const row = Object.assign(document.createElement("div"), { className: "step" });
    [[i - 1, "Back"], [i + 1, "Next"]].forEach(([n, w]) => { if (!links[n]) return;
      const b = Object.assign(document.createElement("a"), { href: links[n].hash, className: w === "Next" ? "btn" : "back", textContent: `${w}: ${links[n].textContent}` }); row.append(b); });
    panes[i].append(row);
  });
  $$('a[href^="#"]', tour).forEach(a => a.addEventListener("click", e => {
    const i = links.findIndex(l => l.hash === a.hash); if (i < 0) return; e.preventDefault(); pick(i, a.closest(".folder") ? true : "go");
    if (a.closest(".step")) links[i].focus({ preventScroll: true });
  }));
  const fromHash = () => { const i = links.findIndex(l => l.hash === location.hash); open(Math.max(i, 0), i > 0 && "go"); };
  fromHash(); addEventListener("hashchange", fromHash);

  /* map view shows each day in short beside the map; full itinerary shows every word */
  const view = v => { itin.dataset.view = v; $$(".views button").forEach(b => b.setAttribute("aria-pressed", b.dataset.v === v)); };
  $$(".views button").forEach(b => b.addEventListener("click", () => view(b.dataset.v)));
  $$(".readday").forEach(b => b.addEventListener("click", () => { const d = b.closest("details"); view("full"); d.scrollIntoView({ block: "center" }); $("summary", d).focus({ preventScroll: true }); }));
  /* opening a day marks where it ends on the map */
  const mark = at => $$(".pt", itin).forEach(g => g.classList.toggle("on", g.dataset.p === at));
  const ds = $$(".days details"); mark(ds[0].dataset.at);
  ds.forEach(d => $("summary", d).addEventListener("click", () => { if (!d.open) mark(d.dataset.at); }));
  /* map in full view */
  $(".zoom").addEventListener("click", () => {
    if (!window.HTMLDialogElement) return;      // very old Safari: the map on the page stays as it is
    const box = Object.assign(document.createElement("dialog"), { className: "mapfull" }), shut = Object.assign(document.createElement("button"), { type: "button", textContent: "Close map" });
    box.setAttribute("aria-label", "Route map"); box.append($(".zoom svg, .zoom img").cloneNode(true), shut); document.body.append(box); box.showModal();
    /* the sharper picture is only fetched for the full view, and replaces the small one once it has arrived */
    const im = $("image, img", box), big = im.dataset.large; if (big) { const p = new Image(); p.onload = () => im.setAttribute(im.localName === "img" ? "src" : "href", big); p.src = big; }
    box.addEventListener("click", e => { if (e.target === box || e.target === shut) box.close(); }); box.addEventListener("close", () => { box.remove(); $(".zoom").focus(); });
  });
}
