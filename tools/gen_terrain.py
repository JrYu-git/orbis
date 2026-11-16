#!/usr/bin/env python3
"""Generate terrain mask for world_conquest grid game.
Terrain types: fertile, desert, hills, basin, plateau, river, ocean"""

COLS = 50
ROWS = 25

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

    # === 高原 PLATEAU (high defense, 0 production) ===
    # Tibetan Plateau
    if 28 <= lat <= 38 and 75 <= lon <= 103:
        return 'plateau'
    # Iranian Plateau
    if 25 <= lat <= 40 and 50 <= lon <= 62:
        return 'plateau'
    # Andes (high mountains along western South America)
    if -35 <= lat <= 5 and -76 <= lon <= -70:
        return 'plateau'
    # Ethiopian Highlands
    if 5 <= lat <= 15 and 35 <= lon <= 42:
        return 'plateau'
    # Colorado Plateau / Rocky Mountains
    if 33 <= lat <= 45 and -115 <= lon <= -105:
        return 'plateau'
    # Mexican Plateau
    if 18 <= lat <= 28 and -107 <= lon <= -97:
        return 'plateau'
    # Anatolian Plateau (Turkey)
    if 37 <= lat <= 42 and 30 <= lon <= 42:
        return 'plateau'
    # Central Siberian Plateau
    if 55 <= lat <= 70 and 80 <= lon <= 115:
        return 'plateau'
    # Greenland interior
    if 70 <= lat <= 84 and -55 <= lon <= -25:
        return 'plateau'
    # East African Highlands (Kenya highlands)
    if -5 <= lat <= 5 and 33 <= lon <= 42:
        return 'plateau'
    # Pamir / Hindu Kush
    if 36 <= lat <= 40 and 68 <= lon <= 75:
        return 'plateau'
    # Armenian Highlands
    if 38 <= lat <= 42 and 42 <= lon <= 48:
        return 'plateau'

    # === 盆地 BASIN (low defense, high production) ===
    # Tarim Basin
    if 37 <= lat <= 42 and 75 <= lon <= 90:
        return 'basin'
    # Congo Basin
    if -5 <= lat <= 3 and 14 <= lon <= 26:
        return 'basin'
    # Amazon Basin
    if -10 <= lat <= 0 and -68 <= lon <= -50:
        return 'basin'
    # Caspian Depression
    if 37 <= lat <= 47 and 47 <= lon <= 55:
        return 'basin'
    # Paris Basin / North European Plain
    if 47 <= lat <= 52 and 0 <= lon <= 8:
        return 'basin'
    # Great Basin (US)
    if 37 <= lat <= 42 and -120 <= lon <= -112:
        return 'basin'
    # Sichuan Basin
    if 28 <= lat <= 33 and 102 <= lon <= 108:
        return 'basin'
    # Chad Basin
    if 8 <= lat <= 15 and 14 <= lon <= 22:
        return 'basin'
    # Murray Basin (Australia)
    if -36 <= lat <= -30 and 138 <= lon <= 148:
        return 'basin'
    # Great Artesian Basin (Australia)
    if -30 <= lat <= -20 and 138 <= lon <= 148:
        return 'basin'

    # === 丘陵 HILLS (high defense, low production) ===
    # Appalachians
    if 33 <= lat <= 42 and -85 <= lon <= -77:
        return 'hills'
    # European Hills / Central European Uplands
    if 47 <= lat <= 55 and 5 <= lon <= 20:
        return 'hills'
    # Scottish Highlands
    if 55 <= lat <= 60 and -8 <= lon <= -2:
        return 'hills'
    # Scandinavian Mountains
    if 58 <= lat <= 70 and 5 <= lon <= 20:
        return 'hills'
    # Southeast Asian Hills
    if 15 <= lat <= 28 and 92 <= lon <= 110:
        return 'hills'
    # Eastern China Hills
    if 22 <= lat <= 32 and 105 <= lon <= 122:
        return 'hills'
    # Ural Mountains
    if 55 <= lat <= 68 and 55 <= lon <= 65:
        return 'hills'
    # Drakensberg (South Africa)
    if -30 <= lat <= -22 and 25 <= lon <= 32:
        return 'hills'
    # Great Dividing Range (Australia)
    if -35 <= lat <= -20 and 145 <= lon <= 153:
        return 'hills'
    # Japanese mountains
    if 33 <= lat <= 42 and 130 <= lon <= 146:
        return 'hills'
    # Korean hills
    if 35 <= lat <= 43 and 124 <= lon <= 131:
        return 'hills'
    # Atlas Mountains (North Africa)
    if 30 <= lat <= 36 and -8 <= lon <= 2:
        return 'hills'
    # Altai / Sayan mountains
    if 48 <= lat <= 55 and 80 <= lon <= 95:
        return 'hills'
    # Caucasus
    if 41 <= lat <= 44 and 42 <= lon <= 50:
        return 'hills'
    # Balkan/Carpathian hills
    if 42 <= lat <= 50 and 18 <= lon <= 30:
        return 'hills'
    # Newfoundland / Maritime hills
    if 45 <= lat <= 52 and -60 <= lon <= -52:
        return 'hills'
    # New England / Canadian Shield hills
    if 45 <= lat <= 52 and -72 <= lon <= -60:
        return 'hills'
    # Sierra Madre (Mexico)
    if 15 <= lat <= 25 and -105 <= lon <= -95:
        return 'hills'
    # Brazilian Highlands
    if -25 <= lat <= -5 and -50 <= lon <= -38:
        return 'hills'
    # Guiana Highlands
    if 0 <= lat <= 8 and -65 <= lon <= -58:
        return 'hills'
    # Southern Alps (NZ)
    if -47 <= lat <= -40 and 166 <= lon <= 175:
        return 'hills'

    # === 荒漠 DESERT (low defense, 0 production) ===
    # Sahara Desert
    if 15 <= lat <= 32 and -17 <= lon <= 30:
        return 'desert'
    # Arabian Desert
    if 15 <= lat <= 30 and 40 <= lon <= 52:
        return 'desert'
    # Gobi Desert
    if 40 <= lat <= 48 and 90 <= lon <= 118:
        return 'desert'
    # Australian Outback (Great Sandy + Gibson + Great Victoria)
    if -30 <= lat <= -18 and 118 <= lon <= 142:
        return 'desert'
    # Kalahari Desert
    if -32 <= lat <= -20 and 12 <= lon <= 25:
        return 'desert'
    # Atacama Desert
    if -27 <= lat <= -18 and -72 <= lon <= -68:
        return 'desert'
    # Sonoran/Chihuahuan Desert
    if 25 <= lat <= 33 and -115 <= lon <= -103:
        return 'desert'
    # Patagonian Desert
    if -52 <= lat <= -40 and -75 <= lon <= -65:
        return 'desert'
    # Namib Desert (coastal)
    if -30 <= lat <= -18 and 10 <= lon <= 15:
        return 'desert'
    # Thar Desert (India/Pakistan)
    if 23 <= lat <= 30 and 68 <= lon <= 74:
        return 'desert'
    # Karakum Desert (Turkmenistan)
    if 38 <= lat <= 42 and 53 <= lon <= 62:
        return 'desert'
    # Kyzylkum Desert (Uzbekistan/Kazakhstan)
    if 40 <= lat <= 45 and 58 <= lon <= 68:
        return 'desert'
    # Great Victoria Desert (south Australia)
    if -35 <= lat <= -28 and 125 <= lon <= 140:
        return 'desert'
    # Taklamakan fringes (if not basin)
    if 36 <= lat <= 42 and 75 <= lon <= 88:
        return 'desert'
    # Arctic desert (northern Canada/Greenland fringes)
    if 70 <= lat <= 72 and -141 <= lon <= -55:
        return 'desert'

    # === 河流 RIVER (low defense, high production) ===
    # Nile Valley
    if 5 <= lat <= 32 and 29 <= lon <= 35:
        return 'river'
    # Mississippi Valley
    if 29 <= lat <= 45 and -95 <= lon <= -88:
        return 'river'
    # Amazon River (main channel corridor)
    if -5 <= lat <= 0 and -62 <= lon <= -48:
        return 'river'
    # Ganges Valley
    if 22 <= lat <= 30 and 75 <= lon <= 90:
        return 'river'
    # Yangtze Valley (lower/middle)
    if 28 <= lat <= 33 and 100 <= lon <= 122:
        return 'river'
    # Yellow River (Huang He)
    if 33 <= lat <= 41 and 100 <= lon <= 120:
        return 'river'
    # Danube Valley
    if 43 <= lat <= 48 and 12 <= lon <= 30:
        return 'river'
    # Volga Valley
    if 50 <= lat <= 58 and 35 <= lon <= 50:
        return 'river'
    # Parana/Paraguay/Plata
    if -35 <= lat <= -15 and -60 <= lon <= -54:
        return 'river'
    # Indus Valley
    if 25 <= lat <= 36 and 68 <= lon <= 75:
        return 'river'
    # Mekong
    if 10 <= lat <= 28 and 100 <= lon <= 108:
        return 'river'
    # Tigris-Euphrates
    if 29 <= lat <= 37 and 41 <= lon <= 48:
        return 'river'
    # Murray-Darling
    if -36 <= lat <= -25 and 140 <= lon <= 150:
        return 'river'
    # Orinoco
    if 2 <= lat <= 8 and -68 <= lon <= -60:
        return 'river'
    # Rhine
    if 46 <= lat <= 52 and 5 <= lon <= 9:
        return 'river'
    # Sao Francisco (Brazil)
    if -20 <= lat <= -8 and -45 <= lon <= -38:
        return 'river'
    # Amur Valley
    if 45 <= lat <= 55 and 115 <= lon <= 140:
        return 'river'
    # Lena/Yenisei/Ob valleys (Siberia)
    if 55 <= lat <= 68 and 70 <= lon <= 110:
        return 'river'
    # Nelson River (Canada)
    if 52 <= lat <= 60 and -100 <= lon <= -92:
        return 'river'
    # Mackenzie River (Canada)
    if 60 <= lat <= 68 and -130 <= lon <= -120:
        return 'river'
    # Yukon River
    if 62 <= lat <= 68 and -150 <= lon <= -135:
        return 'river'
    # Niger River
    if 5 <= lat <= 15 and 0 <= lon <= 8:
        return 'river'
    # Zambezi
    if -18 <= lat <= -10 and 20 <= lon <= 35:
        return 'river'
    # Senegal/Gambia
    if 12 <= lat <= 18 and -17 <= lon <= -12:
        return 'river'

    # === Default: Fertile Plains 沃野 (low defense, high production) ===
    # Everything else that is land = fertile temperate/subtropical zone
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

# Print ASCII art with terrain symbols
symbols = {
    'ocean': '.',
    'fertile': 'F',
    'desert': 'D',
    'hills': 'H',
    'basin': 'B',
    'plateau': 'P',
    'river': '~',
}

print("=== ASCII Terrain Map ===")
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
    print(f"  {t:10s}: {cnt:4d} ({cnt*100//total}%)")

land_total = total - counts.get('ocean', 0)
print(f"  {'land total':10s}: {land_total}")

# Print JavaScript array (using single-char codes for compactness)
code_map = {
    'ocean': 0, 'fertile': 1, 'desert': 2, 'hills': 3,
    'basin': 4, 'plateau': 5, 'river': 6,
}
code_names = {v: k for k, v in code_map.items()}

print("\n=== JavaScript Array (numeric codes) ===")
print("// 0=ocean 1=fertile 2=desert 3=hills 4=basin 5=plateau 6=river")
print("const TERRAIN_MASK = [")
for row in terrain_mask:
    print("  [" + ",".join(str(code_map[c]) for c in row) + "],")
print("];")
