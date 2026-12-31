# Touch Bhutan Travel website
Plain HTML, CSS and JavaScript. Upload everything except `_source`, `docs`, `README.md`, `logo.png` and `background.PNG` to your web hosting.

- **WhatsApp or email address:** edit the top two lines of `assets/js/site.js`. (They also appear in the pages: change `MAIL`, `PHONE` and `ADDRESS` in `_source/build.py` and rebuild.)
- **Tour wording:** edit the text files in `_source/content`, then run `python _source/build.py`. Tour names, lengths and card text are in `_source/tours.py`.
- **Page wording** (Why us, About Bhutan, FAQ, tour lists, festivals, requests): edit the text files in `_source/live`, then rebuild. The menu is `NAV` and `SUB` in `_source/build.py`.
- **Prices, what is included, packing information and reviews:** these are read from the end of each tour's text file in `_source/content` (from the line "1.Tour pricing" on) by `_source/details.py`. Change them there, then rebuild. The four tours whose document has no such part use `PRICES` in `_source/tours.py`; without a price they show "Price on request".
- **Blog:** each post is a text file in `_source/blog`. The top lines are title, photo (a name from `assets/img`), date and summary; leave one empty line, then write the post (`##` starts a section, `*` a list line, `|` a table row, `[words](page.html)` a link). The number in the file name sets the order. Posts in `_source/blog/unused` are not shown; move one back up to show it again. Rebuild afterwards; if you delete or rename a post, also delete its old `blog-....html` page.
- **Languages:** the menu is Google Translate, loaded by `assets/js/site.js` when a visitor opens it. Google decides which languages are listed.
- **Homepage film:** change the scenes in `_source/hero_video.ps1`, run it as its first lines show, then run `python _source/faststart.py assets/video/hero.mp4 assets/video/hero-small.mp4`.
- **Homepage special requests strip:** the photos and names are `OCC` in `_source/pages.py`; the text is in `_source/live/special-requests.txt`. The mountains behind the form and the footer skyline come from `python _source/ridge.py`.
- **Live Google reviews:** paste your Trustindex widget code into `TRUSTINDEX` in `_source/pages.py`, then rebuild.
- **Fonts:** the font names are at the top of `assets/css/style.css`; the Google Fonts link is in `_source/build.py`.
- **Terms and conditions:** edit `_source/live/terms.txt` (`##` starts a section, `*` a list line, `|` a table row).
- **Extra tour notes and route maps:** `TAG`, `TREKDAYS`, `NOTES`, `PICMAPS` (the supplied route maps, in `assets/img/maps`), `MAPS` and `DOCPICS` in `_source/tours.py`.
- **Gallery page and tour photos:** `_source/photos.txt` lists each photo once: name, kind (the button it appears under on the gallery page), description, the pages that show it, original file. Take a page name out of a line to remove the photo from that page. To add photos, put them in the tour's folder, run `python _source/photos.py "D:/WEBSITE TOUCH BHUTAN TRAVEL"`, write the new descriptions in `photos.txt`, then rebuild.
- **Main photos:** `main-...` pictures in `assets/img` come from the files named "Heading" in the tour folders. Others are made with `_source/images.py`.

Direct edits to the .html files are overwritten the next time you rebuild.

## Flights page
Routes, frequencies and flight times are at the top of `_source/flights.py`. Check them with drukair.com.bt and bhutanairlines.bt each season, change the "Last checked" month, then run `python _source/build.py`.

The road borders (`ROADS`) and the colours of the two maps (`LAND`, `SEAC`, `HILL`, `GOLD`, `CREAM`) are in the same file; the matching page colours are under "flights" in `assets/css/style.css`.

The land shapes on the two flight maps come from Natural Earth (public domain) and are stored in `_source/maps.json`, made by `_source/maps.py`.

## Tour pages
- `_source/tourpage.py` lays out every tour page: photo, tabs, overview, itinerary and map, price, gallery, reviews. `assets/js/site.js` shows one tab at a time and adds the Back and Next buttons.
- `_source/routes.py` holds the route maps. `ROUTE` has one entry for each day in a tour's document; if a day is added or removed in the text, add or remove it there too. Trek camps are placed approximately.
- A tour listed in `PICMAPS` shows its supplied map. For the others `_source/routemap.py` draws the map beside the itinerary: landmarks (`MARKS`), names, lines and the credit, which OpenStreetMap's licence requires. The terrain pictures are in `assets/img/terrain`; the roads and trails are in `_source/lines.json`. After changing a place or route, make them again with `_source/terrain.py` (its first lines show how), then rebuild. Trek days with no mapped trail are drawn as a gentle curve.
- Reviews come from each tour's document. Tours without their own show the homepage ones (`SAID` and `TOLD` in `_source/pages.py`), or the live Trustindex reviews once `TRUSTINDEX` is filled in. `UNSURE` in `_source/details.py` holds back reviews that stand under two different names.
