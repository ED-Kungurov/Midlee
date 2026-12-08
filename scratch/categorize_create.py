import json
import zipfile

with open("kubejs/server_scripts/main.js", "r", encoding="utf-8") as f:
    lines = f.readlines()

removed_items = set()
for line in lines[3:875]:
    line = line.strip()
    if line.startswith("//"):
        continue
    if "'" in line:
        parts = line.split("'")
        if len(parts) >= 2:
            removed_items.add(parts[1])

jar = 'mods/create-1.21.1-6.0.10.jar'
advs = {}
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if name.startswith('data/create/advancement/') and name.endswith('.json'):
            data = json.loads(z.read(name).decode('utf-8'))
            if 'display' not in data:
                continue
            adv_id = name.replace('data/create/advancement/', 'create:').replace('.json', '')
            advs[adv_id] = data

# Let's check each advancement's mechanics
# Categories in Create:
# 1. ROOT & BASICS:
# create:root -> kinetic age (root)
# create:andesite_alloy -> parent root
# create:water_wheel -> parent andesite_alloy
# create:windmill -> parent water_wheel
# create:windmill_maxed -> parent andesite_alloy
# create:shifting_gears -> parent windmill
# create:millstone -> parent shifting_gears
# create:andesite_casing -> parent andesite_alloy
#
# What else is basic?
# Is mechanical_press possible? No, removed.
# Is mechanical_mixer possible?
# Let's check mechanical_mixer recipe and trigger:
# In create, mechanical_mixer requires: andesite_casing, cogwheel, whisk.
# Whisk recipe: andesite alloy + iron sheets (replaced with overgeared:iron_plate).
# Wait, can player craft mechanical_mixer?
# Let's check if mechanical_mixer is craftable!

for adv_id, data in advs.items():
    icon = data['display'].get('icon', {}).get('id', '')
    parent = data.get('parent')
    raw = json.dumps(data)
    refs = [r for r in removed_items if r in raw]
    # check custom triggers
    crit = data.get('criteria', {})
    triggers = [v.get('trigger') for v in crit.values()]
    print(f"{adv_id:<32} | parent: {str(parent):<32} | icon: {icon:<32} | direct_removed: {len(refs) > 0}")

