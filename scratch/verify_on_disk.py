import os
import zipfile
import json
import re

print("=== VERIFYING JSON VALIDITY ===")
kjs_base = 'kubejs/data/overgeared_epic_knights/recipe'
json_errors = 0
for root, dirs, files in os.walk(kjs_base):
    for f in files:
        if f.endswith('.json'):
            p = os.path.join(root, f)
            try:
                with open(p, 'r', encoding='utf-8') as fp:
                    json.load(fp)
            except Exception as e:
                print(f"JSON Error in {p}: {e}")
                json_errors += 1
print(f"Total JSON errors: {json_errors}")

print("\n=== VERIFYING MAIN.JS ===")
with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    main_text = f.read()

nq_true = main_text.count('need_quenching: true')
nq_false = main_text.count('need_quenching: false')
print(f"main.js need_quenching: true = {nq_true}, false = {nq_false}")

# Re-run full collision detection from on-disk files
print("\n=== VERIFYING COLLISION COUNT FROM ON-DISK FILES ===")
# 1. Load removed items
removed_items = set()
m = re.search(r'const REMOVED_ITEMS = \[([\s\S]*?)\];', main_text)
if m:
    for line in m.group(1).splitlines():
        line = line.strip().strip(',').strip("'").strip('"')
        if line and not line.startswith('//'):
            removed_items.add(line)

for out_match in re.findall(r"event\.remove\(\{\s*output:\s*['\"]([^'\"]+)['\"]", main_text):
    removed_items.add(out_match)

# 2. Load OG recipes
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

# 3. Load OEK recipes (from jar then disk)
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

for root, dirs, files in os.walk(kjs_base):
    for file in files:
        if file.endswith('.json'):
            p = os.path.join(root, file)
            rel = os.path.relpath(p, kjs_base).replace('\\', '/')
            recipe_id = f"data/overgeared_epic_knights/recipe/{rel}"
            with open(p, 'r', encoding='utf-8') as f:
                try:
                    oek_recipes[recipe_id] = json.load(f)
                except:
                    pass

all_active = {}
for rid, rdata in og_recipes.items():
    res = rdata.get('result', {})
    res_id = res.get('id') if isinstance(res, dict) else res
    if res_id not in removed_items:
        all_active[('OG', rid, res_id)] = rdata

for rid, rdata in oek_recipes.items():
    res = rdata.get('result', {})
    res_id = res.get('id') if isinstance(res, dict) else res
    if res_id not in removed_items:
        all_active[('OEK', rid, res_id)] = rdata

def normalize_ing(ing):
    if not ing:
        return 'EMPTY'
    if isinstance(ing, list):
        return tuple(sorted([normalize_ing(x) for x in ing]))
    if isinstance(ing, dict):
        if 'item' in ing:
            return ing['item']
        if 'tag' in ing:
            return f"tag:{ing['tag']}"
    return str(ing)

def get_placements(pattern, key):
    height = len(pattern)
    width = max(len(row) for row in pattern) if pattern else 0
    padded = [row.ljust(width, ' ') for row in pattern]
    
    placements = []
    for offY in range(0, 3 - height + 1):
        for offX in range(0, 3 - width + 1):
            grid = [[None for _ in range(3)] for _ in range(3)]
            for r in range(height):
                for c in range(width):
                    ch = padded[r][c]
                    if ch != ' ':
                        grid[offY + r][offX + c] = normalize_ing(key.get(ch))
            flat = []
            for r in range(3):
                for c in range(3):
                    flat.append(grid[r][c])
            placements.append(tuple(flat))
    return placements

placements_map = {}
for (src, rid, res_id), rdata in all_active.items():
    placements_map[(src, rid, res_id)] = get_placements(rdata.get('pattern', []), rdata.get('key', {}))

collisions = []
items_list = list(placements_map.items())
for i in range(len(items_list)):
    k1, p1_list = items_list[i]
    for j in range(i + 1, len(items_list)):
        k2, p2_list = items_list[j]
        if k1[2] == k2[2]:
            continue
        common = set(p1_list).intersection(set(p2_list))
        if common:
            collisions.append((k1, k2, common))

print(f"Total active recipes checked: {len(all_active)}")
print(f"Total collisions found on disk: {len(collisions)}")
if collisions:
    for k1, k2, c in collisions:
        print(f"  COLLISION: [{k1[0]}] {k1[2]} <--> [{k2[0]}] {k2[2]}")
else:
    print("ALL ACTIVE RECIPES ARE 100% COLLISION FREE!")

