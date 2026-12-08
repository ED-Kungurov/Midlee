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

# Load OEK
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

# Filter active
active_oek = {}
for rid, rdata in oek_recipes.items():
    res = rdata.get('result', {})
    res_id = res.get('id') if isinstance(res, dict) else res
    if res_id not in removed_items:
        active_oek[rid] = rdata

with open('scratch/active_oek_patterns.txt', 'w', encoding='utf-8') as out:
    for rid, rdata in sorted(active_oek.items()):
        res = rdata.get('result', {})
        res_id = res.get('id') if isinstance(res, dict) else res
        pat = rdata.get('pattern')
        key = rdata.get('key')
        out.write(f"{res_id}\n  file: {rid}\n  pattern: {pat}\n  key: {key}\n\n")

print(f"Written {len(active_oek)} active recipes to scratch/active_oek_patterns.txt")
