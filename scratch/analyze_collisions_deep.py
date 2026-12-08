import os
import zipfile
import json
import re
from collections import defaultdict

# 1. Load removed items from main.js
removed_items = set()
with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

m = re.search(r'const REMOVED_ITEMS = \[([\s\S]*?)\];', text)
if m:
    for line in m.group(1).splitlines():
        line = line.strip().strip(',').strip("'").strip('"')
        if line and not line.startswith('//'):
            removed_items.add(line)

for out_match in re.findall(r"event\.remove\(\{\s*output:\s*['\"]([^'\"]+)['\"]", text):
    removed_items.add(out_match)

# Load recipes
og_recipes = {}
with zipfile.ZipFile('mods/overgeared-neoforge-1.21.1-1.6.20.jar') as z:
    for name in z.namelist():
        if name.startswith('data/overgeared/recipe/') and name.endswith('.json'):
            try:
                data = json.loads(z.read(name).decode('utf-8'))
                if data.get('type') == 'overgeared:forging':
                    og_recipes[name] = data
            except:
                pass

oek_recipes = {}
with zipfile.ZipFile('mods/overgeared_epic_knights-1.21.1-1.1.1.jar') as z:
    for name in z.namelist():
        if name.startswith('data/overgeared_epic_knights/recipe/') and name.endswith('.json'):
            try:
                data = json.loads(z.read(name).decode('utf-8'))
                if data.get('type') == 'overgeared:forging':
                    oek_recipes[name] = data
            except:
                pass

kjs_dir = 'kubejs/data/overgeared_epic_knights/recipe'
if os.path.exists(kjs_dir):
    for root, dirs, files in os.walk(kjs_dir):
        for file in files:
            if file.endswith('.json'):
                p = os.path.join(root, file)
                rel = os.path.relpath(p, 'kubejs/data/overgeared_epic_knights/recipe').replace('\\', '/')
                recipe_id = f"data/overgeared_epic_knights/recipe/{rel}"
                with open(p, 'r', encoding='utf-8') as f:
                    try:
                        oek_recipes[recipe_id] = json.load(f)
                    except:
                        pass

all_recipes = {}
for rid, rdata in og_recipes.items():
    res = rdata.get('result', {})
    res_id = res.get('id') if isinstance(res, dict) else res
    if res_id not in removed_items:
        all_recipes[('OG', rid)] = rdata

for rid, rdata in oek_recipes.items():
    res = rdata.get('result', {})
    res_id = res.get('id') if isinstance(res, dict) else res
    if res_id not in removed_items:
        all_recipes[('OEK', rid)] = rdata

def normalize_ingredient(ing):
    # returns set of items or representation
    if not ing:
        return 'EMPTY'
    if isinstance(ing, list):
        return tuple(sorted([normalize_ingredient(x) for x in ing]))
    if isinstance(ing, dict):
        if 'item' in ing:
            return ing['item']
        if 'tag' in ing:
            return f"tag:{ing['tag']}"
    return str(ing)

def get_3x3_placements(recipe):
    pattern = recipe.get('pattern', [])
    key = recipe.get('key', {})
    height = len(pattern)
    width = max(len(row) for row in pattern) if pattern else 0
    padded = [row.ljust(width, ' ') for row in pattern]
    
    placements = []
    # Test all offsets in 3x3
    for offY in range(0, 3 - height + 1):
        for offX in range(0, 3 - width + 1):
            grid = [[None for _ in range(3)] for _ in range(3)]
            for r in range(height):
                for c in range(width):
                    ch = padded[r][c]
                    if ch != ' ':
                        grid[offY + r][offX + c] = normalize_ingredient(key.get(ch))
            # Flatten to 9 slots
            flat = []
            for r in range(3):
                for c in range(3):
                    flat.append(grid[r][c])
            placements.append(tuple(flat))
    return placements

# Check collisions
# A collision occurs if placement P1 from recipe 1 equals placement P2 from recipe 2
# (meaning placing items in those slots matches BOTH recipes!)
recipe_placements = {}
for (src, rid), rdata in all_recipes.items():
    res = rdata.get('result', {})
    res_id = res.get('id') if isinstance(res, dict) else res
    placements = get_3x3_placements(rdata)
    recipe_placements[(src, rid, res_id)] = placements

# Find all overlapping pairs
overlaps = []
items_list = list(recipe_placements.items())
for i in range(len(items_list)):
    k1, p1_list = items_list[i]
    for j in range(i + 1, len(items_list)):
        k2, p2_list = items_list[j]
        # Skip if same result
        if k1[2] == k2[2]:
            continue
        
        # Check if any placement matches
        common = set(p1_list).intersection(set(p2_list))
        if common:
            overlaps.append((k1, k2, common))

print(f"\n--- FOUND {len(overlaps)} COLLISIONS ---")
for k1, k2, common in overlaps:
    print(f"[{k1[0]}] {k1[2]} ({k1[1]})  COLLIDES WITH  [{k2[0]}] {k2[2]} ({k2[1]})")
    # print sample collision grid
    sample = list(common)[0]
    grid_str = ""
    for r in range(3):
        row_str = " ".join([str(sample[r*3 + c] or '.').replace('tag:', '').replace('overgeared:', '').replace('minecraft:', '') for c in range(3)])
        grid_str += f"    [{row_str}]\n"
    print(f"  Slots count: {len(common)}, Example grid:\n{grid_str}")
