#!/usr/bin/env python3
"""Generate a world map land mask for the world_conquest grid game."""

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
    # Alaska
    if 54 <= lat <= 72 and -170 <= lon <= -141:
        # Trim Arctic
        if lat > 68: return False
        return True
    # Canada main
    if 49 <= lat <= 70 and -141 <= lon <= -55:
        # Hudson Bay
        if 53 <= lat <= 63 and -95 <= lon <= -76:
            return False
        # Arctic islands trim
        if lat > 67 and lon < -100:
            return False
        return True
    # USA continental
    if 25 <= lat <= 49 and -125 <= lon <= -67:
        return True
    # Mexico
    if 15 <= lat <= 32 and -118 <= lon <= -86:
        if lat > 28 and lon < -116:
            return False
        if lat > 26 and lon < -112:
            return False
        return True

    # === GREENLAND ===
    if 59 <= lat <= 84 and -58 <= lon <= -18:
        if lat < 62 and lon > -25: return False
        if lat < 64 and lon > -22: return False
        return True

    # === ICELAND ===
    if 63 <= lat <= 67 and -25 <= lon <= -13:
        return True

    # === CENTRAL AMERICA & CARIBBEAN ===
    if 7 <= lat <= 23 and -92 <= lon <= -58:
        # Narrow it
        if lat > 21 and lon > -75: return False
        if lat < 10 and lon < -83: return False
        return True
    # Cuba
    if 19 <= lat <= 24 and -85 <= lon <= -74:
        return True
    # Hispaniola
    if 17 <= lat <= 20 and -72 <= lon <= -68:
        return True

    # === SOUTH AMERICA ===
    if -56 <= lat <= 13 and -82 <= lon <= -34:
        # East coast tapering
        if lat > 5:
            if lon > -50: return False
        if lat > 10:
            if lon > -55: return False
        # South tapering
        if lat < -38:
            if lon < -73 or lon > -65: return False
        if lat < -48:
            if lon < -74 or lon > -69: return False
        # West coast (Andes)
        if lat > -5 and lon < -78:
            return False
        if lat > 0 and lon < -77:
            return False
        return True

    # === EUROPE ===
    if 36 <= lat <= 72 and -10 <= lon <= 45:
        # Mediterranean Sea
        if 30 <= lat <= 36 and -6 <= lon <= 36:
            # Italy
            if 37 <= lat <= 47 and 7 <= lon <= 15:
                if lat < 44 and (lon < 9 or lon > 14): return False
                if lat < 41 and (lon < 11 or lon > 13): return False
                return True
            # Greece
            if 37 <= lat <= 42 and 20 <= lon <= 27:
                return True
            # Iberia south
            if 36 <= lat <= 37 and -9 <= lon <= -5:
                return True
            return False
        # Black Sea
        if 41 <= lat <= 47 and 28 <= lon <= 42:
            if lat < 44 and lon > 34 and lon < 40: return False
            return True
        # Caspian Sea
        if 37 <= lat <= 47 and 47 <= lon <= 54:
            return False
        return True

    # UK & Ireland
    if 50 <= lat <= 59 and -10 <= lon <= 2:
        return True

    # Scandinavia (part of Europe above)

    # === AFRICA ===
    if -35 <= lat <= 38 and -18 <= lon <= 52:
        # Red Sea
        if 12 <= lat <= 30 and 33 <= lon <= 44:
            if lon > 37 + (lat - 12) * 0.3:
                return False
        # West Africa coast
        if lat > 15 and lon < -17:
            return False
        if lat > 20 and lon < -15:
            return False
        # South Africa tapering
        if lat < -28:
            if lon < 14 or lon > 35: return False
        if lat < -33:
            if lon < 17 or lon > 28: return False
        # Sahara gap (Mediterranean)
        if lat > 32 and lon < 10:
            return False
        if lat > 33 and lon < 25:
            return False
        return True

    # Madagascar
    if -26 <= lat <= -12 and 43 <= lon <= 51:
        if lat < -24 and lon > 47: return False
        return True

    # === MIDDLE EAST ===
    if 12 <= lat <= 42 and 35 <= lon <= 62:
        # Persian Gulf
        if 24 <= lat <= 30 and 49 <= lon <= 58:
            if lat < 27 and lon > 52: return False
            return True
        return True

    # === ASIA ===
    # Russia/Siberia
    if 50 <= lat <= 78 and 30 <= lon <= 180:
        # Caspian
        if 37 <= lat <= 47 and 47 <= lon <= 55:
            return False
        # Arctic trim
        if lat > 72:
            return False
        return True

    # Central Asia
    if 35 <= lat <= 50 and 50 <= lon <= 90:
        return True

    # Mongolia/China north
    if 35 <= lat <= 50 and 90 <= lon <= 125:
        return True

    # China south
    if 18 <= lat <= 35 and 75 <= lon <= 125:
        return True

    # Korea
    if 33 <= lat <= 43 and 124 <= lon <= 131:
        return True

    # Japan
    if 30 <= lat <= 46 and 128 <= lon <= 146:
        if lat < 33 and lon < 130: return False
        return True

    # India
    if 6 <= lat <= 36 and 68 <= lon <= 92:
        # Tapering south
        if lat < 15:
            if lon < 72 or lon > 82: return False
        if lat < 10:
            if lon < 75 or lon > 80: return False
        if lat < 7:
            return False
        return True

    # Sri Lanka
    if 5 <= lat <= 10 and 79 <= lon <= 82:
        return True

    # Southeast Asia (mainland)
    if 8 <= lat <= 28 and 92 <= lon <= 110:
        return True

    # Indonesia/Malaysia
    if -10 <= lat <= 8 and 95 <= lon <= 141:
        # Gaps between islands
        if lat < 0 and lon > 120 and lon < 125:
            return False
        if lat < -3 and lon > 120 and lon < 130:
            return False
        return True

    # Philippines
    if 5 <= lat <= 20 and 117 <= lon <= 127:
        if lat > 17 and lon < 120: return False
        return True

    # Papua New Guinea
    if -11 <= lat <= -1 and 141 <= lon <= 156:
        return True

    # === AUSTRALIA ===
    if -44 <= lat <= -10 and 112 <= lon <= 154:
        # Gulf of Carpentaria
        if -17 >= lat >= -12 and 137 <= lon <= 143:
            if lat > -14 and lon > 139: return False
        # Great Australian Bight
        if lat < -32 and lon < 130 and lon > 118:
            if lat < -35: return False
        return True

    # Tasmania
    if -44 <= lat <= -40 and 144 <= lon <= 149:
        return True

    # === NEW ZEALAND ===
    if -47 <= lat <= -34 and 166 <= lon <= 179:
        # North Island
        if -41 <= lat <= -34 and 172 <= lon <= 179:
            return True
        # South Island
        if -47 <= lat <= -40 and 166 <= lon <= 175:
            return True
        return False

    # === ANTARCTICA (trimmed) ===
    if lat <= -68:
        if lat <= -78:
            return True
        # Antarctic Peninsula only
        if -78 <= lat <= -68 and -70 <= lon <= -55:
            return True
        # Ross Sea / Weddell Sea gaps
        if -75 <= lat <= -68 and 160 <= lon <= 180:
            return True
        if -73 <= lat <= -68 and -30 <= lon <= 20:
            return True
        return False

    return False


# Generate land mask
land_mask = []
for r in range(ROWS):
    row = []
    lat = get_lat(r)
    for c in range(COLS):
        lon = get_lon(c)
        row.append(1 if is_land(lat, lon) else 0)
    land_mask.append(row)

# Print ASCII art
print("=== ASCII World Map ===")
for row in land_mask:
    print("".join("#" if c else "." for c in row))

land_count = sum(sum(row) for row in land_mask)
print(f"\nLand cells: {land_count}/{COLS*ROWS} ({land_count*100//(COLS*ROWS)}%)")

# Zone distribution
def get_zone(r, c):
    if 10 <= r <= 14 and 22 <= c <= 28:
        return 'core'
    if 6 <= r <= 18 and 15 <= c <= 35:
        return 'mid'
    return 'outer'

zone_land = {'core': 0, 'mid': 0, 'outer': 0}
for r in range(ROWS):
    for c in range(COLS):
        if land_mask[r][c]:
            zone_land[get_zone(r, c)] += 1

print(f"\nZone distribution (land only):")
for z, count in zone_land.items():
    print(f"  {z}: {count} cells")
print(f"  Total land: {sum(zone_land.values())}")

# Print JavaScript array
print("\n=== JavaScript Array ===")
print("const LAND_MASK = [")
for row in land_mask:
    print("  [" + ",".join(str(c) for c in row) + "],")
print("];")
