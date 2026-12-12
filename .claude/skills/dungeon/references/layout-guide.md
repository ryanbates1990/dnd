# Map layout guide

Maps are rectangles on a grid, rendered by `tools/mapgen.py` to a printable SVG (1 square = 5 ft = 1 inch by default, for minis) plus a Mermaid node diagram.

## Spec (JSON)
Coordinates are grid cells, origin top-left, x to the right, y downward.

```json
{
  "title": "Site name",
  "rooms":     [{"id": "1", "name": "Entry cellar", "x": 0, "y": 4, "w": 8, "h": 6}],
  "corridors": [{"x": 8, "y": 6, "w": 5, "h": 1}],
  "doors":     [{"x": 8, "y": 6, "side": "w"}],
  "features":  [{"x": 3, "y": 6, "kind": "enemy", "label": "Smugglers' lookout"}],
  "entrances": [{"x": 0, "y": 6, "side": "w", "name": "Cellar hatch", "kind": "main"}]
}
```

- **rooms:** unique `id`, `name`, position and size. Rooms must not overlap.
- **corridors:** rectangles, open to any room or corridor they touch (no wall between). Use 1 or 2 cells wide.
- **doors:** `x,y` is a floor cell and `side` (n/s/e/w) is the edge of that cell the door sits on. Use doors where two rooms touch without a corridor, or to mark a door at a corridor end.
- **features:** `kind` is `hazard`, `treasure`, `stairs`, `enemy`, or `other`; `label` appears in the legend. Must sit on a floor cell.
- **entrances:** a floor cell and the exterior `side`; `kind` is `main`, `secret`, or `unusual`. Aim for at least 2.

## Sizing (cells)
- Small room 4x4 to 6x6, medium 8x8, large 10x12, set piece or cavern 12x14 and up.
- Corridors 1 cell wide (tight) or 2 (comfortable).
- Leave at least 1 empty cell between rooms that are not meant to touch; touching rooms are walled unless a door joins them.
- Keep the whole map under about 60 x 40 cells so it prints on a few pages.

## Make it non-linear
- Connect some pair of rooms by two different routes (a loop).
- Put a second entrance on a different side of the map, ideally into a middle room.
- Avoid a single corridor that is the only way to half the site unless it is a deliberate barrier.

## Running it
```
python tools/mapgen.py <path>/map.json
```
- **ERROR** (overlap, door or feature off the floor, a room not connected): fix and rerun.
- **WARN**: fewer than 2 entrances, no loops, or a chokepoint. Add a loop or entrance, or keep the chokepoint and call it out as a deliberate barrier in the note.
- Output: `map.svg` and `map.mmd` next to the JSON. Paste `map.mmd` into the note's Mermaid block.
