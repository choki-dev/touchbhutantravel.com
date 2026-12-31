# Terrain route maps: plan
**Goal:** real terrain and real roads on the itinerary maps. **Spec:** ../specs/2026-12-25-terrain-route-maps-design.md
**Architecture:** `_source/terrain.py` (run once) turns elevation tiles into `assets/img/terrain.webp` + `terrain-large.webp` and OpenStreetMap data into `_source/lines.json`, all in the `XY` projection. `tourpage.py` reads `lines.json` when building.
**Constraints:** no outside service at view time; Flights maps unchanged; day marking and full view still work.
- [x] 1. Fetch elevation tiles, roads, trails, rivers.
- [x] 2. `terrain.py`: base pictures. Check: Jomolhari summit and Paro valley fall at the right pixels and heights.
- [x] 3. `lines.json`: key "a|b" -> points for every pair in ROADS_ and every foot leg. Check: every leg present, ends within 3 units of its places, length no less than the straight line.
- [x] 4. `rmap()`: terrain, rivers, casing lines, landmarks, credit; full view swaps to the large picture. Missing leg falls back to a straight line.
- [x] 5. Build one page (10-day cultural tour), screenshot desktop, phone and full view, show the owner.
- [x] 6. After approval: all tours, README, full rebuild; check only tour pages changed.
