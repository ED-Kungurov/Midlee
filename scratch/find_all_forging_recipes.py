import os
import zipfile
import json
import re

# 1. Load removed items from main.js
removed_items = set()
with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

# Look for REMOVED_ITEMS array or similar
m = re.search(r'const REMOVED_ITEMS = \[([\s\S]*?)\];', text)
if m:
    items_block = m.group(1)
    for line in items_block.splitlines():
        line = line.strip().strip(',').strip("'").strip('"')
        if line and not line.startswith('//'):
            removed_items.add(line)
print(f"Loaded {len(removed_items)} removed items from REMOVED_ITEMS")

# Also check event.remove({ output: '...' })
for out_match in re.findall(r"event\.remove\(\{\s*output:\s*['\"]([^'\"]+)['\"]", text):
    removed_items.add(out_match)
print(f"Total removed items including event.remove: {len(removed_items)}")

# 2. Extract and inspect all forging recipes from overgeared jar
og_recipes = {}
with zipfile.ZipFile('mods/overgeared-neoforge-1.21.1-1.6.20.jar') as z:
    for name in z.namelist():
        if name.startswith('data/overgeared/recipe/') and name.endswith('.json'):
            try:
                data = json.loads(z.read(name).decode('utf-8'))
                if data.get('type') == 'overgeared:forging':
                    og_recipes[name] = data
            except Exception as e:
                pass
print(f"Loaded {len(og_recipes)} forging recipes from overgeared jar")

# 3. Extract and inspect all forging recipes from overgeared_epic_knights jar
oek_jar_recipes = {}
with zipfile.ZipFile('mods/overgeared_epic_knights-1.21.1-1.1.1.jar') as z:
    for name in z.namelist():
        if name.startswith('data/overgeared_epic_knights/recipe/') and name.endswith('.json'):
            try:
                data = json.loads(z.read(name).decode('utf-8'))
                if data.get('type') == 'overgeared:forging':
                    oek_jar_recipes[name] = data
            except Exception as e:
                pass
print(f"Loaded {len(oek_jar_recipes)} forging recipes from overgeared_epic_knights jar")

# 4. Check overrides in kubejs/data/overgeared_epic_knights/
kjs_data_recipes = {}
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
                        kjs_data_recipes[recipe_id] = json.load(f)
                    except Exception as e:
                        pass
print(f"Loaded {len(kjs_data_recipes)} recipe overrides from kubejs/data/overgeared_epic_knights/")

