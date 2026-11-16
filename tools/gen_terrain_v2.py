#!/usr/bin/env python3
"""Generate 200x100 terrain mask for world_conquest grid game.
Outputs: ASCII art (for visual check) + JS string array (for embedding)."""

COLS = 200
ROWS = 100

def get_lat(row):
    return 90 - (row + 0.5) * 180 / ROWS

def get_lon(col):
    return -180 + (col + 0.5) * 360 / COLS

def is_land(lat, lon):
    if lon > 180: lon -= 360
    if lon < -180: lon += 360

    # === NORTH AMERICA ===
    if 54 <= lat <= 72 and -170 <= lon <= -141:
        if lat > 68: return False
        return True
    if 49 <= lat <= 70 and -141 <= lon <= -55:
        if 53 <= lat <= 63 and -95 <= lon <= -76: return False
        if lat > 67 and lon < -100: return False
        return True
    if 25 <= lat <= 49 and -125 <= lon <= -67: return True
    if 15 <= lat <= 32 and -118 <= lon <= -86:
        if lat > 28 and lon < -116: return False
        if lat > 26 and lon < -112: return False
        return True

    # === GREENLAND ===
    if 59 <= lat <= 84 and -58 <= lon <= -18:
        if lat < 62 and lon > -25: return False
        if lat < 64 and lon > -22: return False
        return True

    # === ICELAND ===
    if 63 <= lat <= 67 and -25 <= lon <= -13: return True

    # === CENTRAL AMERICA & CARIBBEAN ===
    if 7 <= lat <= 23 and -92 <= lon <= -58:
        if lat > 21 and lon > -75: return False
        if lat < 10 and lon < -83: return False
        return True
    if 19 <= lat <= 24 and -85 <= lon <= -74: return True
    if 17 <= lat <= 20 and -72 <= lon <= -68: return True

    # === SOUTH AMERICA ===
    if -56 <= lat <= 13 and -82 <= lon <= -34:
        if lat > 5 and lon > -50: return False
        if lat > 10 and lon > -55: return False
        if lat < -38 and (lon < -73 or lon > -65): return False
        if lat < -48 and (lon < -74 or lon > -69): return False
        if lat > -5 and lon < -78: return False
        if lat > 0 and lon < -77: return False
        return True

    # === EUROPE ===
    if 36 <= lat <= 72 and -10 <= lon <= 45:
        if 30 <= lat <= 36 and -6 <= lon <= 36:
            if 37 <= lat <= 47 and 7 <= lon <= 15:
                if lat < 44 and (lon < 9 or lon > 14): return False
                if lat < 41 and (lon < 11 or lon > 13): return False
                return True
            if 37 <= lat <= 42 and 20 <= lon <= 27: return True
            if 36 <= lat <= 37 and -9 <= lon <= -5: return True
            return False
        if 41 <= lat <= 47 and 28 <= lon <= 42:
            if lat < 44 and lon > 34 and lon < 40: return False
            return True
        if 37 <= lat <= 47 and 47 <= lon <= 54: return False
        return True
    if 50 <= lat <= 59 and -10 <= lon <= 2: return True

    # === AFRICA ===
    if -35 <= lat <= 38 and -18 <= lon <= 52:
        if 12 <= lat <= 30 and 33 <= lon <= 44:
            if lon > 37 + (lat - 12) * 0.3: return False
        if lat > 15 and lon < -17: return False
        if lat > 20 and lon < -15: return False
        if lat < -28 and (lon < 14 or lon > 35): return False
        if lat < -33 and (lon < 17 or lon > 28): return False
        if lat > 32 and lon < 10: return False
        if lat > 33 and lon < 25: return False
        return True
    if -26 <= lat <= -12 and 43 <= lon <= 51:
        if lat < -24 and lon > 47: return False
        return True

    # === MIDDLE EAST ===
    if 12 <= lat <= 42 and 35 <= lon <= 62:
        if 24 <= lat <= 30 and 49 <= lon <= 58:
            if lat < 27 and lon > 52: return False
            return True
        return True

    # === ASIA ===
    if 50 <= lat <= 78 and 30 <= lon <= 180:
        if 37 <= lat <= 47 and 47 <= lon <= 55: return False
        if lat > 72: return False
        return True
    if 35 <= lat <= 50 and 50 <= lon <= 90: return True
    if 35 <= lat <= 50 and 90 <= lon <= 125: return True
    if 18 <= lat <= 35 and 75 <= lon <= 125: return True
    if 33 <= lat <= 43 and 124 <= lon <= 131: return True
    if 30 <= lat <= 46 and 128 <= lon <= 146:
        if lat < 33 and lon < 130: return False
        return True
    if 6 <= lat <= 36 and 68 <= lon <= 92:
        if lat < 15 and (lon < 72 or lon > 82): return False
        if lat < 10 and (lon < 75 or lon > 80): return False
        if lat < 7: return False
        return True
    if 5 <= lat <= 10 and 79 <= lon <= 82: return True
    if 8 <= lat <= 28 and 92 <= lon <= 110: return True
    if -10 <= lat <= 8 and 95 <= lon <= 141:
        if lat < 0 and lon > 120 and lon < 125: return False
        if lat < -3 and lon > 120 and lon < 130: return False
        return True
    if 5 <= lat <= 20 and 117 <= lon <= 127:
        if lat > 17 and lon < 120: return False
        return True
    if -11 <= lat <= -1 and 141 <= lon <= 156: return True

    # === AUSTRALIA ===
    if -44 <= lat <= -10 and 112 <= lon <= 154:
        if -17 >= lat >= -12 and 137 <= lon <= 143:
            if lat > -14 and lon > 139: return False
        if lat < -32 and lon < 130 and lon > 118:
            if lat < -35: return False
        return True
    if -44 <= lat <= -40 and 144 <= lon <= 149: return True

    # === NEW ZEALAND ===
    if -47 <= lat <= -34 and 166 <= lon <= 179:
        if -41 <= lat <= -34 and 172 <= lon <= 179: return True
        if -47 <= lat <= -40 and 166 <= lon <= 175: return True
        return False

    # === ANTARCTICA (trimmed) ===
    if lat <= -68:
        if lat <= -78: return True
        if -78 <= lat <= -68 and -70 <= lon <= -55: return True
        if -75 <= lat <= -68 and 160 <= lon <= 180: return True
        if -73 <= lat <= -68 and -30 <= lon <= 20: return True
        return False

    return False


def get_terrain(lat, lon):
    """Assign terrain type based on geographic features."""
    if not is_land(lat, lon):
        return 'ocean'

    # === PLATEAU ===
    if 28 <= lat <= 38 and 75 <= lon <= 103: return 'plateau'
    if 25 <= lat <= 40 and 50 <= lon <= 62: return 'plateau'
    if -35 <= lat <= 5 and -76 <= lon <= -70: return 'plateau'
    if 5 <= lat <= 15 and 35 <= lon <= 42: return 'plateau'
    if 33 <= lat <= 45 and -115 <= lon <= -105: return 'plateau'
    if 18 <= lat <= 28 and -107 <= lon <= -97: return 'plateau'
    if 37 <= lat <= 42 and 30 <= lon <= 42: return 'plateau'
    if 55 <= lat <= 70 and 80 <= lon <= 115: return 'plateau'
    if 70 <= lat <= 84 and -55 <= lon <= -25: return 'plateau'
    if -5 <= lat <= 5 and 33 <= lon <= 42: return 'plateau'
    if 36 <= lat <= 40 and 68 <= lon <= 75: return 'plateau'
    if 38 <= lat <= 42 and 42 <= lon <= 48: return 'plateau'

    # === BASIN ===
    if 37 <= lat <= 42 and 75 <= lon <= 90: return 'basin'
    if -5 <= lat <= 3 and 14 <= lon <= 26: return 'basin'
    if -10 <= lat <= 0 and -68 <= lon <= -50: return 'basin'
    if 37 <= lat <= 47 and 47 <= lon <= 55: return 'basin'
    if 47 <= lat <= 52 and 0 <= lon <= 8: return 'basin'
    if 37 <= lat <= 42 and -120 <= lon <= -112: return 'basin'
    if 28 <= lat <= 33 and 102 <= lon <= 108: return 'basin'
    if 8 <= lat <= 15 and 14 <= lon <= 22: return 'basin'
    if -36 <= lat <= -30 and 138 <= lon <= 148: return 'basin'
    if -30 <= lat <= -20 and 138 <= lon <= 148: return 'basin'

    # === HILLS ===
    if 33 <= lat <= 42 and -85 <= lon <= -77: return 'hills'
    if 47 <= lat <= 55 and 5 <= lon <= 20: return 'hills'
    if 55 <= lat <= 60 and -8 <= lon <= -2: return 'hills'
    if 58 <= lat <= 70 and 5 <= lon <= 20: return 'hills'
    if 15 <= lat <= 28 and 92 <= lon <= 110: return 'hills'
    if 22 <= lat <= 32 and 105 <= lon <= 122: return 'hills'
    if 55 <= lat <= 68 and 55 <= lon <= 65: return 'hills'
    if -30 <= lat <= -22 and 25 <= lon <= 32: return 'hills'
    if -35 <= lat <= -20 and 145 <= lon <= 153: return 'hills'
    if 33 <= lat <= 42 and 130 <= lon <= 146: return 'hills'
    if 35 <= lat <= 43 and 124 <= lon <= 131: return 'hills'
    if 30 <= lat <= 36 and -8 <= lon <= 2: return 'hills'
    if 48 <= lat <= 55 and 80 <= lon <= 95: return 'hills'
    if 41 <= lat <= 44 and 42 <= lon <= 50: return 'hills'
    if 42 <= lat <= 50 and 18 <= lon <= 30: return 'hills'
    if 45 <= lat <= 52 and -60 <= lon <= -52: return 'hills'
    if 45 <= lat <= 52 and -72 <= lon <= -60: return 'hills'
    if 15 <= lat <= 25 and -105 <= lon <= -95: return 'hills'
    if -25 <= lat <= -5 and -50 <= lon <= -38: return 'hills'
    if 0 <= lat <= 8 and -65 <= lon <= -58: return 'hills'
    if -47 <= lat <= -40 and 166 <= lon <= 175: return 'hills'

    # === DESERT ===
    if 15 <= lat <= 32 and -17 <= lon <= 30: return 'desert'
    if 15 <= lat <= 30 and 40 <= lon <= 52: return 'desert'
    if 40 <= lat <= 48 and 90 <= lon <= 118: return 'desert'
    if -30 <= lat <= -18 and 118 <= lon <= 142: return 'desert'
    if -32 <= lat <= -20 and 12 <= lon <= 25: return 'desert'
    if -27 <= lat <= -18 and -72 <= lon <= -68: return 'desert'
    if 25 <= lat <= 33 and -115 <= lon <= -103: return 'desert'
    if -52 <= lat <= -40 and -75 <= lon <= -65: return 'desert'
    if -30 <= lat <= -18 and 10 <= lon <= 15: return 'desert'
    if 23 <= lat <= 30 and 68 <= lon <= 74: return 'desert'
    if 38 <= lat <= 42 and 53 <= lon <= 62: return 'desert'
    if 40 <= lat <= 45 and 58 <= lon <= 68: return 'desert'
    if -35 <= lat <= -28 and 125 <= lon <= 140: return 'desert'
    if 36 <= lat <= 42 and 75 <= lon <= 88: return 'desert'
    if 70 <= lat <= 72 and -141 <= lon <= -55: return 'desert'

    # === RIVER ===
    if 5 <= lat <= 32 and 29 <= lon <= 35: return 'river'
    if 29 <= lat <= 45 and -95 <= lon <= -88: return 'river'
    if -5 <= lat <= 0 and -62 <= lon <= -48: return 'river'
    if 22 <= lat <= 30 and 75 <= lon <= 90: return 'river'
    if 28 <= lat <= 33 and 100 <= lon <= 122: return 'river'
    if 33 <= lat <= 41 and 100 <= lon <= 120: return 'river'
    if 43 <= lat <= 48 and 12 <= lon <= 30: return 'river'
    if 50 <= lat <= 58 and 35 <= lon <= 50: return 'river'
    if -35 <= lat <= -15 and -60 <= lon <= -54: return 'river'
    if 25 <= lat <= 36 and 68 <= lon <= 75: return 'river'
    if 10 <= lat <= 28 and 100 <= lon <= 108: return 'river'
    if 29 <= lat <= 37 and 41 <= lon <= 48: return 'river'
    if -36 <= lat <= -25 and 140 <= lon <= 150: return 'river'
    if 2 <= lat <= 8 and -68 <= lon <= -60: return 'river'
    if 46 <= lat <= 52 and 5 <= lon <= 9: return 'river'
    if -20 <= lat <= -8 and -45 <= lon <= -38: return 'river'
    if 45 <= lat <= 55 and 115 <= lon <= 140: return 'river'
    if 55 <= lat <= 68 and 70 <= lon <= 110: return 'river'
    if 52 <= lat <= 60 and -100 <= lon <= -92: return 'river'
    if 60 <= lat <= 68 and -130 <= lon <= -120: return 'river'
    if 62 <= lat <= 68 and -150 <= lon <= -135: return 'river'
    if 5 <= lat <= 15 and 0 <= lon <= 8: return 'river'
    if -18 <= lat <= -10 and 20 <= lon <= 35: return 'river'
    if 12 <= lat <= 18 and -17 <= lon <= -12: return 'river'

    return 'fertile'


# Generate terrain mask
terrain_mask = []
for r in range(ROWS):
    row = []
    lat = get_lat(r)
    for c in range(COLS):
        lon = get_lon(c)
        row.append(get_terrain(lat, lon))
    terrain_mask.append(row)

# Print ASCII art
symbols = {
    'ocean': '.', 'fertile': 'F', 'desert': 'D', 'hills': 'H',
    'basin': 'B', 'plateau': 'P', 'river': '~',
}

print("=== ASCII Terrain Map (200x100) ===")
print("Legend: .=ocean F=fertile D=desert H=hills B=basin P=plateau ~=river")
print()
for row in terrain_mask:
    print("".join(symbols.get(c, '?') for c in row))

# Count terrain types
counts = {}
for row in terrain_mask:
    for c in row:
        counts[c] = counts.get(c, 0) + 1

total = COLS * ROWS
print(f"\nTerrain distribution ({total} total cells):")
for t in ['ocean', 'fertile', 'desert', 'hills', 'basin', 'plateau', 'river']:
    cnt = counts.get(t, 0)
    print(f"  {t:10s}: {cnt:5d} ({cnt*100//total}%)")

land_total = total - counts.get('ocean', 0)
print(f"  {'land total':10s}: {land_total}")

# Output JS string array
code_map = {
    'ocean': '0', 'fertile': '1', 'desert': '2', 'hills': '3',
    'basin': '4', 'plateau': '5', 'river': '6',
}

print("\n=== JS String Array ===")
print("const TERRAIN_STR = [")
for row in terrain_mask:
    s = "".join(code_map[c] for c in row)
    print(f'  "{s}",')
print("];")
