import os, zipfile, json, re

# Load removed items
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

# Load base recipes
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

# Filter active recipes
active_recipes = {}
for rid, rdata in og_recipes.items():
    res = rdata.get('result', {})
    res_id = res.get('id') if isinstance(res, dict) else res
    if res_id not in removed_items:
        active_recipes[('OG', rid, res_id)] = rdata

for rid, rdata in oek_recipes.items():
    res = rdata.get('result', {})
    res_id = res.get('id') if isinstance(res, dict) else res
    if res_id not in removed_items:
        active_recipes[('OEK', rid, res_id)] = rdata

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

def check_all_collisions(test_recipe_map):
    # test_recipe_map: dict of (src, rid, res_id) -> rdata
    placements_map = {}
    for (src, rid, res_id), rdata in test_recipe_map.items():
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
    return collisions

base_collisions = check_all_collisions(active_recipes)
print(f"Base collisions count: {len(base_collisions)}")

