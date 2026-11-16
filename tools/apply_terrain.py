#!/usr/bin/env python3
"""Replace zone system with terrain system in world_conquest_map.html"""
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE, 'world_conquest_map.html')

if not os.path.exists(FILE):
    print("ERROR: 找不到 " + FILE)
    print("请先运行 build_html.py 生成 world_conquest_map.html")
    raise SystemExit(1)

with open(FILE, 'r', encoding='utf-8') as f:
    content = f.read()

# ============================================================
# 1. Replace LAND_MASK data block + zone functions
# ============================================================
# Find from "const LAND_MASK = [" to the end of isLand function
old_block = re.search(
    r'const TERRAIN_MASK = \[.*?\];\s*'
    r'// Count land cells\s*'
    r'const LAND_CELL_COUNT = LAND_MASK\.flat\(\)\.filter\(x => x\)\.length;\s*'
    r'// Zone boundaries.*?\s*'
    r'function getZone\(r, c\) \{.*?\}\s*'
    r'function isLand\(r, c\) \{.*?\}',
    content, re.DOTALL
)
if not old_block:
    print("ERROR: Could not find LAND_MASK block")
    exit(1)

new_block = """const TERRAIN_MASK = [
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,5,5,5,5,5,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,5,5,5,5,5,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
  [0,1,1,1,6,6,1,6,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,3,3,1,1,1,1,1,3,1,6,5,5,5,5,5,1,1,1,1,1,1,1,1,1],
  [0,1,1,1,1,1,1,1,1,1,1,6,0,0,1,1,1,0,0,0,0,0,0,0,3,1,1,1,1,1,6,6,1,3,1,6,5,5,5,5,5,1,1,1,1,1,1,1,1,1],
  [0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,3,3,0,0,0,0,0,0,0,1,4,3,3,1,1,6,6,1,1,1,1,3,3,1,1,1,6,6,6,1,1,1,1,1,1],
  [0,0,0,0,0,0,0,0,1,5,1,1,6,1,1,1,0,0,0,0,0,0,0,0,1,1,1,3,3,1,0,0,4,2,1,1,1,2,2,2,2,1,0,1,1,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,1,5,1,1,6,3,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,6,5,5,5,5,5,5,5,6,6,6,3,3,3,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,1,2,2,1,1,1,1,1,0,0,0,0,0,0,0,2,2,2,2,2,2,6,1,2,5,5,2,5,5,5,5,4,3,3,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,1,5,5,1,1,1,0,0,0,0,0,0,0,0,2,2,2,2,2,2,6,1,2,1,1,1,1,1,1,3,3,1,1,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,0,0,0,0,0,1,1,1,6,1,4,1,6,0,1,1,1,0,1,0,0,1,6,0,1,1,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,3,1,0,0,0,0,1,1,1,6,1,1,1,6,5,1,0,0,0,1,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,5,1,4,4,1,1,0,0,1,1,1,1,1,4,4,1,5,1,0,0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,5,1,4,4,3,3,0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,0,1,1,1,1,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,5,1,1,1,3,3,0,0,1,1,1,1,1,1,6,6,1,1,0,0,0,0,0,0,0,0,0,1,1,1,1,1,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,5,2,1,6,3,3,0,0,1,1,1,1,2,2,1,1,1,1,0,0,0,0,0,0,0,0,0,2,2,2,4,4,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,5,1,1,6,1,1,0,0,0,0,0,0,0,2,3,1,0,0,0,0,0,0,0,0,0,0,0,2,2,2,4,4,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,4,4,0,0,0,1],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,3,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1],
  [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
  [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
];

const PLAYABLE_CELL_COUNT = COLS * ROWS;

// Get terrain code for a cell
function getTerrain(r, c) {
  if (r < 0 || r >= ROWS || c < 0 || c >= COLS) return 0;
  return TERRAIN_MASK[r][c];
}

// All cells are playable (ocean can be occupied)
function isPlayable(r, c) {
  return r >= 0 && r < ROWS && c >= 0 && c < COLS;
}"""

content = content[:old_block.start()] + new_block + content[old_block.end():]
print("1. LAND_MASK -> TERRAIN_MASK: OK")

# ============================================================
# 2. Replace ZONE constants (already done by first edit, but let's verify)
# ============================================================
# The first edit already replaced ZONE_AP etc with TERRAIN constants
# But let's make sure the comment header is also updated
content = content.replace(
    "// WORLD MAP LAND MASK  (50×25, 1=land 0=ocean)",
    "// TERRAIN MASK  (50×25, 0=ocean 1=fertile 2=desert 3=hills 4=basin 5=plateau 6=river)"
)
print("2. Comment header: OK")

# ============================================================
# 3. Replace createGame() map creation
# ============================================================
old_create = """function createGame() {
  const map = [];
  for (let r = 0; r < ROWS; r++) {
    map[r] = [];
    for (let c = 0; c < COLS; c++) {
      if (!LAND_MASK[r][c]) {
        map[r][c] = { zone: 'ocean', owner: null, defLeft: 0, ocean: true };
      } else {
        const zone = getZone(r, c);
        map[r][c] = { zone, owner: null, defLeft: ZONE_DEF_EMPTY[zone], ocean: false };
      }
    }
  }"""

new_create = """function createGame() {
  const map = [];
  for (let r = 0; r < ROWS; r++) {
    map[r] = [];
    for (let c = 0; c < COLS; c++) {
      const terrain = TERRAIN_MASK[r][c];
      map[r][c] = { terrain, owner: null, defLeft: TERRAIN_DEF_EMPTY[terrain] };
    }
  }"""

if old_create in content:
    content = content.replace(old_create, new_create)
    print("3. createGame map init: OK")
else:
    print("3. createGame map init: NOT FOUND (trying regex)")
    m = re.search(r'function createGame\(\) \{.*?ocean: true \};.*?ocean: false \};.*?\}', content, re.DOTALL)
    if m:
        content = content[:m.start()] + new_create + content[m.end():]
        print("3. createGame map init: OK (regex)")
    else:
        print("3. createGame map init: FAILED")

# ============================================================
# 4. Replace country placement (outer cells -> low-value terrain)
# ============================================================
old_place = """  // Place on outer land cells
  const outerCells = [];
  for (let r = 0; r < ROWS; r++)
    for (let c = 0; c < COLS; c++)
      if (LAND_MASK[r][c] && getZone(r, c) === 'outer') outerCells.push([r, c]);
  shuffleArray(outerCells);
  for (let i = 0; i < TOTAL_COUNTRIES; i++) {
    const [r, c] = outerCells[i];
    map[r][c].owner = i;
    map[r][c].defLeft = ZONE_DEF_OWNED[getZone(r, c)];
    countries[i].cells.push([r, c]);
  }"""

new_place = """  // Place on low-value terrain cells (ocean, desert, plateau - 0 AP)
  const lowValueCells = [];
  const otherCells = [];
  for (let r = 0; r < ROWS; r++) {
    for (let c = 0; c < COLS; c++) {
      const t = TERRAIN_MASK[r][c];
      if (TERRAIN_AP[t] === 0) lowValueCells.push([r, c]);
      else otherCells.push([r, c]);
    }
  }
  shuffleArray(lowValueCells);
  shuffleArray(otherCells);
  const startCells = [...lowValueCells, ...otherCells];
  for (let i = 0; i < TOTAL_COUNTRIES; i++) {
    const [r, c] = startCells[i];
    map[r][c].owner = i;
    map[r][c].defLeft = TERRAIN_DEF_OWNED[TERRAIN_MASK[r][c]];
    countries[i].cells.push([r, c]);
  }"""

if old_place in content:
    content = content.replace(old_place, new_place)
    print("4. Country placement: OK")
else:
    print("4. Country placement: NOT FOUND")

# ============================================================
# 5. Replace getNeighbors (isLand -> isPlayable)
# ============================================================
old_neighbors = """function getNeighbors(r, c) {
  const nb = [];
  if (r > 0 && isLand(r-1, c)) nb.push([r-1, c]);
  if (r < ROWS-1 && isLand(r+1, c)) nb.push([r+1, c]);
  if (c > 0 && isLand(r, c-1)) nb.push([r, c-1]);
  if (c < COLS-1 && isLand(r, c+1)) nb.push([r, c+1]);
  return nb;
}"""

new_neighbors = """function getNeighbors(r, c) {
  const nb = [];
  if (r > 0) nb.push([r-1, c]);
  if (r < ROWS-1) nb.push([r+1, c]);
  if (c > 0) nb.push([r, c-1]);
  if (c < COLS-1) nb.push([r, c+1]);
  return nb;
}"""

if old_neighbors in content:
    content = content.replace(old_neighbors, new_neighbors)
    print("5. getNeighbors: OK")
else:
    print("5. getNeighbors: NOT FOUND")

# ============================================================
# 6. Replace calcActionPoints
# ============================================================
old_ap = """  let territoryAP = 0;
  for (const [r, c] of country.cells) {
    territoryAP += ZONE_AP[getZone(r, c)];
  }"""

new_ap = """  let territoryAP = 0;
  for (const [r, c] of country.cells) {
    territoryAP += TERRAIN_AP[TERRAIN_MASK[r][c]];
  }"""

if old_ap in content:
    content = content.replace(old_ap, new_ap)
    print("6. calcActionPoints: OK")
else:
    print("6. calcActionPoints: NOT FOUND")

# ============================================================
# 7. Replace attackCell zone references
# ============================================================
old_attack_zone = "    const zone = cell.zone;"
new_attack_zone = "    const terrain = cell.terrain;"
if old_attack_zone in content:
    content = content.replace(old_attack_zone, new_attack_zone)
    print("7a. attackCell zone var: OK")

old_attack_def = "    cell.defLeft = ZONE_DEF_OWNED[zone];"
new_attack_def = "    cell.defLeft = TERRAIN_DEF_OWNED[terrain];"
if old_attack_def in content:
    content = content.replace(old_attack_def, new_attack_def)
    print("7b. attackCell def reset: OK")
else:
    print("7b. attackCell def reset: NOT FOUND")

# ============================================================
# 8. Replace rebellion def reset
# ============================================================
old_rebel_def = "      cell.defLeft = ZONE_DEF_OWNED[cell.zone];"
new_rebel_def = "      cell.defLeft = TERRAIN_DEF_OWNED[cell.terrain];"
if old_rebel_def in content:
    content = content.replace(old_rebel_def, new_rebel_def, 1)  # only first occurrence (rebellion)
    print("8a. Rebellion def reset: OK")
else:
    print("8a. Rebellion def reset: NOT FOUND")

# God revolt def reset (second occurrence)
old_god_revolt_def = "      nbCell.defLeft = ZONE_DEF_OWNED[nbCell.zone];"
new_god_revolt_def = "      nbCell.defLeft = TERRAIN_DEF_OWNED[nbCell.terrain];"
if old_god_revolt_def in content:
    content = content.replace(old_god_revolt_def, new_god_revolt_def)
    print("8b. God revolt def reset: OK")
else:
    print("8b. God revolt def reset: NOT FOUND")

# ============================================================
# 9. Replace meteor def reset
# ============================================================
old_meteor_def = "          cell.defLeft = ZONE_DEF_EMPTY[cell.zone];"
new_meteor_def = "          cell.defLeft = TERRAIN_DEF_EMPTY[cell.terrain];"
if old_meteor_def in content:
    content = content.replace(old_meteor_def, new_meteor_def)
    print("9. Meteor def reset: OK")
else:
    print("9. Meteor def reset: NOT FOUND")

# ============================================================
# 10. Replace render() function
# ============================================================
old_render = """function render() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  for (let r = 0; r < ROWS; r++) {
    for (let c = 0; c < COLS; c++) {
      const cell = G.map[r][c];
      const x = c * CELL, y = r * CELL;

      // Ocean cells - deep blue
      if (cell.ocean) {
        ctx.fillStyle = ZONE_BG.ocean;
        ctx.fillRect(x, y, CELL, CELL);
        continue;
      }

      // Land cells
      ctx.fillStyle = ZONE_BG[cell.zone];
      ctx.fillRect(x, y, CELL, CELL);

      if (cell.owner !== null) {
        const col = G.alliances[G.countries[cell.owner].allianceId].color;
        ctx.fillStyle = hexAlpha(col, 0.75);
        ctx.fillRect(x+1, y+1, CELL-2, CELL-2);
      }

      ctx.strokeStyle = '#1a1a2a';
      ctx.lineWidth = 0.5;
      ctx.strokeRect(x, y, CELL, CELL);

      // Zone boundary highlights
      if ([6,18].includes(r) || [15,35].includes(c) || [10,14].includes(r) || [22,28].includes(c)) {
        ctx.strokeStyle = '#3a3a5a';
        ctx.lineWidth = 1;
        ctx.strokeRect(x, y, CELL, CELL);
      }

      // Defense bar
      if (cell.owner !== null) {
        const maxDef = ZONE_DEF_OWNED[cell.zone];
        const pct = cell.defLeft / maxDef;
        ctx.fillStyle = '#001100';
        ctx.fillRect(x+1, y+CELL-3, CELL-2, 2);
        ctx.fillStyle = pct > 0.5 ? '#00cc44' : pct > 0.25 ? '#ffaa00' : '#ff3300';
        ctx.fillRect(x+1, y+CELL-3, (CELL-2)*pct, 2);
      }

      // Country tag
      if (cell.owner !== null) {
        const country = G.countries[cell.owner];
        const tag = country.name[0];
        ctx.fillStyle = '#ffffffcc';
        ctx.font = 'bold 7px sans-serif';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(tag, x + CELL/2, y + CELL/2 - 1);
      }
    }
  }

  // Zone boundary lines
  ctx.strokeStyle = '#555588';
  ctx.lineWidth = 1.5;
  ctx.strokeRect(15*CELL, 6*CELL, 21*CELL, 13*CELL);
  ctx.strokeRect(22*CELL, 10*CELL, 7*CELL, 5*CELL);

  // Highlight current actor
  if (G && G.phase === 'running' && G.currentActorIdx < G.turnOrder.length) {
    const actor = G.countries[G.turnOrder[G.currentActorIdx]];
    if (!actor.eliminated) {
      ctx.strokeStyle = '#ffffff';
      ctx.lineWidth = 2;
      ctx.setLineDash([3, 3]);
      for (const [r, c] of actor.cells) {
        ctx.strokeRect(c*CELL+1, r*CELL+1, CELL-2, CELL-2);
      }
      ctx.setLineDash([]);
    }
  }
}"""

new_render = """function render() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  for (let r = 0; r < ROWS; r++) {
    for (let c = 0; c < COLS; c++) {
      const cell = G.map[r][c];
      const x = c * CELL, y = r * CELL;

      // Terrain background
      ctx.fillStyle = TERRAIN_BG[cell.terrain];
      ctx.fillRect(x, y, CELL, CELL);

      if (cell.owner !== null) {
        const col = G.alliances[G.countries[cell.owner].allianceId].color;
        ctx.fillStyle = hexAlpha(col, 0.72);
        ctx.fillRect(x+1, y+1, CELL-2, CELL-2);
      }

      ctx.strokeStyle = '#1a1a2a';
      ctx.lineWidth = 0.5;
      ctx.strokeRect(x, y, CELL, CELL);

      // Defense bar
      if (cell.owner !== null) {
        const maxDef = TERRAIN_DEF_OWNED[cell.terrain];
        const pct = cell.defLeft / maxDef;
        ctx.fillStyle = '#001100';
        ctx.fillRect(x+1, y+CELL-3, CELL-2, 2);
        ctx.fillStyle = pct > 0.5 ? '#00cc44' : pct > 0.25 ? '#ffaa00' : '#ff3300';
        ctx.fillRect(x+1, y+CELL-3, (CELL-2)*pct, 2);
      }

      // Country tag
      if (cell.owner !== null) {
        const country = G.countries[cell.owner];
        const tag = country.name[0];
        ctx.fillStyle = '#ffffffcc';
        ctx.font = 'bold 7px sans-serif';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(tag, x + CELL/2, y + CELL/2 - 1);
      }
    }
  }

  // Highlight current actor
  if (G && G.phase === 'running' && G.currentActorIdx < G.turnOrder.length) {
    const actor = G.countries[G.turnOrder[G.currentActorIdx]];
    if (!actor.eliminated) {
      ctx.strokeStyle = '#ffffff';
      ctx.lineWidth = 2;
      ctx.setLineDash([3, 3]);
      for (const [r, c] of actor.cells) {
        ctx.strokeRect(c*CELL+1, r*CELL+1, CELL-2, CELL-2);
      }
      ctx.setLineDash([]);
    }
  }
}"""

if old_render in content:
    content = content.replace(old_render, new_render)
    print("10. render(): OK")
else:
    print("10. render(): NOT FOUND")

# ============================================================
# 11. Replace tooltip
# ============================================================
old_tooltip = """  if (cell.ocean) {
    tip.innerHTML = `海洋 [${r},${c}]`;
    tip.style.display = 'block';
    tip.style.left = (e.clientX + 14) + 'px';
    tip.style.top  = (e.clientY + 14) + 'px';
    return;
  }
  let html = `格子 [${r},${c}]<br>区域: ${{core:'核心(4pt)',mid:'中圈(2pt)',outer:'外圈(1pt)'}[cell.zone]}<br>`;
  if (cell.owner !== null) {
    const country = G.countries[cell.owner];
    const alliance = G.alliances[country.allianceId];
    html += `归属: ${country.name} (${alliance.name})<br>`;
    html += `防御: ${cell.defLeft}/${ZONE_DEF_OWNED[cell.zone]}<br>`;
    html += `该国领土: ${country.cells.length}格 AP:${country.actionPoints}`;
  } else {
    html += `空地 防御: ${cell.defLeft}/${ZONE_DEF_EMPTY[cell.zone]}`;
  }"""

new_tooltip = """  const tName = TERRAIN_NAMES[cell.terrain];
  const tAP = TERRAIN_AP[cell.terrain];
  const tDefE = TERRAIN_DEF_EMPTY[cell.terrain];
  const tDefO = TERRAIN_DEF_OWNED[cell.terrain];
  let html = `[${r},${c}] ${tName} (产${tAP}pt 防空${tDefE}/${tDefO})<br>`;
  if (cell.owner !== null) {
    const country = G.countries[cell.owner];
    const alliance = G.alliances[country.allianceId];
    html += `归属: ${country.name} (${alliance.name})<br>`;
    html += `防御: ${cell.defLeft}/${tDefO}<br>`;
    html += `该国领土: ${country.cells.length}格 AP:${country.actionPoints}`;
  } else {
    html += `空地 防御: ${cell.defLeft}/${tDefE}`;
  }"""

if old_tooltip in content:
    content = content.replace(old_tooltip, new_tooltip)
    print("11. Tooltip: OK")
else:
    print("11. Tooltip: NOT FOUND")

# ============================================================
# 12. Replace drawBlankMap()
# ============================================================
old_blank = """function drawBlankMap() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  for (let r = 0; r < ROWS; r++) {
    for (let c = 0; c < COLS; c++) {
      const x = c * CELL, y = r * CELL;
      if (!LAND_MASK[r][c]) {
        // Ocean
        ctx.fillStyle = ZONE_BG.ocean;
        ctx.fillRect(x, y, CELL, CELL);
      } else {
        // Land
        const zone = getZone(r, c);
        ctx.fillStyle = ZONE_BG[zone];
        ctx.fillRect(x, y, CELL, CELL);
        ctx.strokeStyle = '#1a1a2a';
        ctx.lineWidth = 0.5;
        ctx.strokeRect(x, y, CELL, CELL);
      }
    }
  }
  // Zone boundary lines
  ctx.strokeStyle = '#555588';
  ctx.lineWidth = 1.5;
  ctx.strokeRect(15*CELL, 6*CELL, 21*CELL, 13*CELL);
  ctx.strokeRect(22*CELL, 10*CELL, 7*CELL, 5*CELL);
}"""

new_blank = """function drawBlankMap() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  for (let r = 0; r < ROWS; r++) {
    for (let c = 0; c < COLS; c++) {
      const x = c * CELL, y = r * CELL;
      const terrain = TERRAIN_MASK[r][c];
      ctx.fillStyle = TERRAIN_BG[terrain];
      ctx.fillRect(x, y, CELL, CELL);
      ctx.strokeStyle = '#1a1a2a';
      ctx.lineWidth = 0.5;
      ctx.strokeRect(x, y, CELL, CELL);
    }
  }
}"""

if old_blank in content:
    content = content.replace(old_blank, new_blank)
    print("12. drawBlankMap(): OK")
else:
    print("12. drawBlankMap(): NOT FOUND")

# ============================================================
# 13. Replace canvas click handler (isLand -> isPlayable)
# ============================================================
old_click = "  if (!isLand(gr, gc)) return; // Skip ocean"
new_click = "  if (!isPlayable(gr, gc)) return;"
if old_click in content:
    content = content.replace(old_click, new_click)
    print("13a. Click handler isLand->isPlayable: OK")

# Also replace isLand in meteor handler
old_meteor_land = "        if (!isLand(nr, nc)) continue;"
if old_meteor_land in content:
    # Replace all occurrences (meteor uses it)
    content = content.replace("if (!isLand(nr, nc)) continue;", "if (!isPlayable(nr, nc)) continue;")
    print("13b. Meteor isLand->isPlayable: OK")

# ============================================================
# 14. Replace showWin LAND_CELL_COUNT
# ============================================================
content = content.replace("LAND_CELL_COUNT", "PLAYABLE_CELL_COUNT")
print("14. LAND_CELL_COUNT -> PLAYABLE_CELL_COUNT: OK")

# ============================================================
# 15. Replace intro screen text about zones
# ============================================================
old_intro_zones = """        <p>地图分 <strong>3 圈</strong>：</p>
        <ul>
          <li><em>外圈</em>（深紫底）：每格 1 分</li>
          <li><em>中圈</em>（深蓝底）：每格 2 分</li>
          <li><em>核心</em>（深棕底）：每格 4 分</li>
        </ul>
        <p>中心的格子最值钱，越外面越便宜——所以大家都会往中间打。</p>"""

new_intro_zones = """        <p>地图分 <strong>6 种地形</strong>：</p>
        <ul>
          <li><em>沃野</em>（绿底）：低防高产 3pt</li>
          <li><em>荒漠</em>（沙色底）：低防 0pt</li>
          <li><em>丘陵</em>（棕底）：高防低产 1pt</li>
          <li><em>盆地</em>（深绿底）：低防高产 3pt</li>
          <li><em>高原</em>（黄褐底）：高防 0pt</li>
          <li><em>河流</em>（蓝绿底）：低防高产 3pt</li>
        </ul>
        <p>海洋也可占领（低防0pt），是扩张通道。高产低防的地形最抢手！</p>"""

if old_intro_zones in content:
    content = content.replace(old_intro_zones, new_intro_zones)
    print("15a. Intro zones text: OK")
else:
    print("15a. Intro zones text: NOT FOUND")

# Replace AP explanation
old_ap_text = """      <li><strong>领土分</strong>：你占的每格按区域加分（外1/中2/核4）</li>"""
new_ap_text = """      <li><strong>领土分</strong>：你占的每格按地形加分（沃野/盆地/河流=3pt，丘陵=1pt，荒漠/高原/海洋=0pt）</li>"""
if old_ap_text in content:
    content = content.replace(old_ap_text, new_ap_text)
    print("15b. Intro AP text: OK")
else:
    print("15b. Intro AP text: NOT FOUND")

# Replace intro map stats
old_stats = """      <li><strong>50×25 网格</strong>，叠加真实世界地图轮廓，海洋格不可用</li>
      <li><strong>539 格陆地</strong>，3 圈区域（外圈 392 格 / 中圈 112 格 / 核心 35 格）</li>
      <li>核心区位于<strong>非洲/中东</strong>（地图中心），最值钱</li>
      <li><strong>10 个联盟</strong>，每联盟 10 个国家，共 <strong>100 国</strong></li>
      <li>开局每国在外圈陆地随机占 1 格，中心无人——大家从边缘往里打</li>"""

new_stats = """      <li><strong>50×25 网格</strong>，叠加真实世界地图轮廓，<strong>全部 1250 格可玩</strong></li>
      <li>地形分布：沃野 386 / 荒漠 33 / 丘陵 30 / 盆地 16 / 高原 44 / 河流 30 / 海洋 711</li>
      <li>高原（青藏/伊朗/安第斯）和丘陵是天然防线，沃野/盆地/河流是战略目标</li>
      <li><strong>10 个联盟</strong>，每联盟 10 个国家，共 <strong>100 国</strong></li>
      <li>开局每国在低价值地形（荒漠/高原/海洋）随机占 1 格——从贫瘠之地向富庶之地扩张</li>"""

if old_stats in content:
    content = content.replace(old_stats, new_stats)
    print("15c. Intro stats: OK")
else:
    print("15c. Intro stats: NOT FOUND")

# Replace battle rules about zone defense
old_battle = """      <li>AP ≥ 防御值 → <strong>占领</strong>！防御值重置为该区域的满值</li>"""
new_battle = """      <li>AP ≥ 防御值 → <strong>占领</strong>！防御值重置为该地形的满值</li>"""
if old_battle in content:
    content = content.replace(old_battle, new_battle)
    print("15d. Battle rules text: OK")
else:
    print("15d. Battle rules text: NOT FOUND")

# ============================================================
# 16. Replace mini map zone references in intro
# ============================================================
old_mini_zone = """  function miniZone(r, c) {
    if (r >= 1 && r <= 2 && c >= 1 && c <= 2) return 'core';
    return 'outer';
  }
  const miniBg = { core: '#4a2a1a', outer: '#1a0a2a' };"""
new_mini_zone = """  const miniBg = { fertile: '#2a4a1a', desert: '#4a3a1a', hills: '#3a2a1a', basin: '#1a3a2a', plateau: '#5a4a2a', river: '#1a3a4a', ocean: '#0a1928' };
  function miniTerrain(r, c) {
    if (r === 0 && c === 0) return 'desert';
    if (r === 1 && c === 1) return 'fertile';
    if (r === 1 && c === 2) return 'basin';
    if (r === 2 && c === 1) return 'hills';
    if (r === 2 && c === 2) return 'plateau';
    return 'ocean';
  }"""
if old_mini_zone in content:
    content = content.replace(old_mini_zone, new_mini_zone)
    print("16a. Mini map zone function: OK")
else:
    print("16a. Mini map zone function: NOT FOUND")

# Fix mini map rendering to use terrain
old_mini_render = """      const z = miniZone(r, c);
      mctx.fillStyle = miniBg[z];"""
new_mini_render = """      const z = miniTerrain(r, c);
      mctx.fillStyle = miniBg[z];"""
if old_mini_render in content:
    content = content.replace(old_mini_render, new_mini_render)
    print("16b. Mini map render: OK")
else:
    print("16b. Mini map render: NOT FOUND")

# Fix mini map zone check
old_mini_check = """      if (z === 'core') {"""
new_mini_check = """      if (z === 'fertile' || z === 'basin' || z === 'river') {"""
if old_mini_check in content:
    content = content.replace(old_mini_check, new_mini_check)
    print("16c. Mini map zone check: OK")
else:
    print("16c. Mini map zone check: NOT FOUND")

# Fix mini map labels
old_mini_labels = """  mctx.fillText('外圈(1pt)', S * 0.5, S * 0 - 4 < 0 ? 10 : S * 0 - 4);
  mctx.fillText('核心(4pt)', S * 1.5, S * 1.5);"""
new_mini_labels = """  mctx.fillText('海洋(0pt)', S * 0.5, 10);
  mctx.fillText('沃野(3pt)', S * 1.5, S * 1.5);"""
if old_mini_labels in content:
    content = content.replace(old_mini_labels, new_mini_labels)
    print("16d. Mini map labels: OK")
else:
    print("16d. Mini map labels: NOT FOUND")

# Fix mini map defense values
old_mini_def = """  const miniDef = [
    [2, 2, 2, 2],
    [2, 8, 8, 2],
    [2, 2, 2, 2],
    [2, 2, 2, 2],
  ];
  const miniMaxDef = [
    [2, 2, 2, 2],
    [2, 8, 8, 2],
    [2, 2, 2, 2],
    [2, 2, 2, 2],
  ];"""
new_mini_def = """  const miniDef = [
    [1, 1, 2, 1],
    [4, 2, 2, 4],
    [4, 8, 8, 4],
    [1, 1, 2, 1],
  ];
  const miniMaxDef = [
    [1, 1, 2, 1],
    [4, 2, 2, 4],
    [4, 8, 8, 4],
    [1, 1, 2, 1],
  ];"""
if old_mini_def in content:
    content = content.replace(old_mini_def, new_mini_def)
    print("16e. Mini map defense: OK")
else:
    print("16e. Mini map defense: NOT FOUND")

# ============================================================
# 17. Check for any remaining ZONE_ references
# ============================================================
remaining = re.findall(r'ZONE_\w+', content)
if remaining:
    print(f"\nWARNING: {len(remaining)} remaining ZONE_ references found:")
    for m in set(remaining):
        count = remaining.count(m)
        print(f"  {m}: {count} occurrences")
else:
    print("\n17. No remaining ZONE_ references: OK")

# Check for remaining getZone/isLand/LAND_MASK references
remaining2 = re.findall(r'\bgetZone\b|\bisLand\b|\bLAND_MASK\b|\bLAND_CELL_COUNT\b', content)
if remaining2:
    print(f"WARNING: Remaining old references: {set(remaining2)}")
else:
    print("18. No remaining old function references: OK")

# Write output next to this script
TMP = os.path.join(BASE, 'terrain_output.html')
with open(TMP, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"\nDone! File written: {TMP}")
print(f"File size: {len(content)} chars")
