import os, zipfile, json, re

with open('scratch/test_candidates.py', 'r', encoding='utf-8') as f:
    code = f.read()
exec(compile(code, 'test_candidates.py', 'exec'))

# Construct full map of all 198 recipes: 34 OG + 164 OEK
full_map = dict(clean_base_map)
for rid, (pat, key, res_id) in proposals.items():
    orig = active_recipes[('OEK', rid, res_id)]
    new_data = dict(orig)
    new_data['pattern'] = pat
    new_data['key'] = key
    new_data['requires_blueprint'] = False
    full_map[('OEK', rid, res_id)] = new_data

# Also set requires_blueprint = False on all clean_base_map recipes
for k in list(full_map.keys()):
    full_map[k]['requires_blueprint'] = False

colls = check_all_collisions(full_map)
print(f"Total active recipes: {len(full_map)}")
print(f"Total collisions with requires_blueprint=False on ALL recipes: {len(colls)}")
if colls:
    for c in colls:
        print("  Coll:", c[0][2], "vs", c[1][2])
else:
    print("SUCCESS: 0 collisions anywhere!")

