# Terrain route maps: design (approved 2026-12-25)
**Why:** the itinerary map is a flat shape with straight roads; visitors should see the landscape they will travel through.
**Goals:** shaded terrain base from real elevation data in site colours (green foothills, tan valleys, white northern peaks; outside Bhutan faded); faint main rivers; roads follow OpenStreetMap; treks dotted, following mapped trails where they exist; landmarks on the route (e.g. Dochu La, Jomolhari); OpenStreetMap credit under the map.
**Keep:** open day marked on map, "Click for full view" (with a sharper picture), Flights page maps unchanged.
**Not doing:** live zoomable map, satellite photo.
**Constraints:** static site, no outside service at view time; trek camps are approximate. Same projection as now (`XY` in tourpage.py).
**Approaches:** shaded terrain (picked: fast, readable, on brand); satellite (dark, clashes); live map (outside service, slow).
**Order:** one finished tour page shown first, then the rest.
**Builder's calls:** image sizes, colours, line smoothing, landmark list.
