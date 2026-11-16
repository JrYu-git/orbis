#!/usr/bin/env python3
"""Build final HTML by injecting terrain data into template."""
import os

BASE = os.path.dirname(os.path.abspath(__file__))

# Read terrain data
with open(os.path.join(BASE, 'terrain_array.js'), 'r', encoding='utf-8') as f:
    terrain_data = f.read().strip()

# Read template
with open(os.path.join(BASE, 'template.html'), 'r', encoding='utf-8') as f:
    template = f.read()

# Replace placeholder
html = template.replace('__TERRAIN_DATA__', terrain_data)

# Verify replacement
if '__TERRAIN_DATA__' in html:
    print("ERROR: placeholder not replaced!")
    exit(1)

# Write final file
out_path = os.path.join(BASE, 'world_conquest_map.html')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(html)

# Stats
size_kb = len(html) / 1024
lines = html.count('\n') + 1
print(f"OK: {out_path}")
print(f"Size: {size_kb:.1f} KB, {lines} lines")
