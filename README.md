# Touch Bhutan Travel website
Plain HTML, CSS and JavaScript. Upload everything except `_source`, `README.md`, `logo.png` and `background.PNG` to your web hosting.

- **WhatsApp or email address:** edit the top two lines of `assets/js/site.js`. (They also appear in the pages: change `MAIL`, `PHONE` and `ADDRESS` in `_source/build.py` and rebuild.)
- **Tour wording:** edit the text files in `_source/content`, then run `python _source/build.py`. Tour names, lengths and card text are in `_source/tours.py`.
- **Page wording** (Why us, About Bhutan, FAQ, tour lists, festivals, requests): edit the text files in `_source/live`, then rebuild. The menu is `NAV` and `SUB` in `_source/build.py`.
- **Prices:** edit `PRICES` in `_source/tours.py`, then rebuild. Tours without a price show "On request".
- **Homepage film:** change the scenes in `_source/hero_video.ps1`, run it as its first lines show, then run `python _source/faststart.py assets/video/hero.mp4 assets/video/hero-small.mp4`.
- **Homepage special requests strip:** the photos and names are `OCC` in `_source/pages.py`; the text is in `_source/live/special-requests.txt`. The mountains behind the form and the footer skyline come from `python _source/ridge.py`.
- **Live Google reviews:** paste your Trustindex widget code into `TRUSTINDEX` in `_source/pages.py`, then rebuild.
- **Fonts:** the font names are at the top of `assets/css/style.css`; the Google Fonts link is in `_source/build.py`.
- **Terms and conditions:** edit `_source/live/terms.txt` (`##` starts a section, `*` a list line, `|` a table row).
- **Extra tour notes and route maps:** `TAG`, `TREKDAYS`, `NOTES`, `MAPS` and `DOCPICS` (photos from the Word documents) in `_source/tours.py`.
- **Gallery page photos:** `_source/gallery.txt` lists each extra photo as name, description, original file. Pictures are in `assets/img/gallery`. The first part of the name (landscape, culture, festival, adventure, wildlife) decides the filter it appears under. Delete a line to take a photo off the page.
- **Photos:** run `python _source/images.py "D:/WEBSITE TOUCH BHUTAN TRAVEL"` after changing the list inside it.

Direct edits to the .html files are overwritten the next time you rebuild.

## Flights page
Routes, frequencies and flight times are at the top of `_source/flights.py`. Check them with drukair.com.bt and bhutanairlines.bt each season, change the "Last checked" month, then run `python _source/build.py`.

The land shapes on the two flight maps come from Natural Earth (public domain) and are stored in `_source/maps.json`, made by `_source/maps.py`.

## Tour pages
- `_source/tourpage.py` lays out every tour page: photo, tabs, overview, itinerary and map, price, gallery, reviews. `assets/js/site.js` shows one tab at a time and adds the Back and Next buttons.
- `_source/routes.py` holds the route maps. `ROUTE` has one entry for each day in a tour's document; if a day is added or removed in the text, add or remove it there too. Trek camps are placed approximately.
- Prices come from `PRICES` in `_source/tours.py`. A tour without prices shows "Price on request".
- Reviews are the same ones as the homepage (`SAID` and `TOLD` in `_source/pages.py`), or the live Trustindex reviews once `TRUSTINDEX` is filled in.
