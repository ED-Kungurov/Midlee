import os, zipfile, json, re
from collections import defaultdict

# Run the detailed breakdown
with open('scratch/analyze_collisions_deep.py', 'r', encoding='utf-8') as f:
    code = f.read()

# We can import or run and format cleanly
exec(compile(code, 'analyze_collisions_deep.py', 'exec'))

og_collisions = [x for x in overlaps if x[0][0] == 'OG' or x[1][0] == 'OG']
oek_collisions = [x for x in overlaps if x[0][0] == 'OEK' and x[1][0] == 'OEK']

print("\n" + "="*50)
print(f"COLLISIONS WITH BASE OVERGEARED RECIPES ({len(og_collisions)}):")
print("="*50)
for k1, k2, common in og_collisions:
    print(f"* OG: {k1[2]} <--> OEK: {k2[2]}")
    print(f"    OG recipe: {k1[1]}")
    print(f"    OEK recipe: {k2[1]}")
    sample = list(common)[0]
    items_in_sample = [x for x in sample if x is not None]
    print(f"    Matching items: {items_in_sample}")

print("\n" + "="*50)
print(f"COLLISIONS BETWEEN OEK RECIPES ({len(oek_collisions)}):")
print("="*50)
for k1, k2, common in oek_collisions:
    print(f"* OEK 1: {k1[2]} <--> OEK 2: {k2[2]}")
    print(f"    Recipe 1: {k1[1]}")
    print(f"    Recipe 2: {k2[1]}")
    sample = list(common)[0]
    items_in_sample = [x for x in sample if x is not None]
    print(f"    Matching items: {items_in_sample}")

