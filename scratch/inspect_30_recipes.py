import os, zipfile, json

def get_recipe_json(rel_path):
    # check kubejs first
    kjs_path = os.path.join('kubejs/data/overgeared_epic_knights/recipe', rel_path.replace('data/overgeared_epic_knights/recipe/', ''))
    if os.path.exists(kjs_path):
        with open(kjs_path, 'r', encoding='utf-8') as f:
            return json.load(f), 'kubejs'
    # check jar
    with zipfile.ZipFile('mods/overgeared_epic_knights-1.21.1-1.1.1.jar') as z:
        if rel_path in z.namelist():
            return json.loads(z.read(rel_path).decode('utf-8')), 'jar'
    return None, 'none'

with open('scratch/collisions_summary.txt', 'r', encoding='utf-8') as f:
    text = f.read()

import re
colliding_oek_files = sorted(list(set(re.findall(r'data/overgeared_epic_knights/recipe/[^\)\s]+', text))))

by_type = {}
for fpath in colliding_oek_files:
    parts = fpath.split('/')
    item_type = parts[-2]
    by_type.setdefault(item_type, []).append(fpath)

with open('scratch/colliding_recipes_content.txt', 'w', encoding='utf-8') as out:
    for itype, files in sorted(by_type.items()):
        out.write(f"\n{'='*20} {itype} {'='*20}\n")
        for f in files:
            rdata, src = get_recipe_json(f)
            out.write(f"File: {f} (source: {src})\n")
            out.write(f"Result: {rdata.get('result')}\n")
            out.write(f"Pattern:\n")
            for row in rdata.get('pattern', []):
                out.write(f"  '{row}'\n")
            out.write(f"Key: {rdata.get('key')}\n\n")

print("Done writing colliding_recipes_content.txt")
