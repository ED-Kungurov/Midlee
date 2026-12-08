import os, zipfile, json, re

with open('scratch/solve_collisions.py', 'r', encoding='utf-8') as f:
    code = f.read()
exec(compile(code, 'solve_collisions.py', 'exec'))

# List of 30 colliding file paths
with open('scratch/collisions_summary.txt', 'r', encoding='utf-8') as f:
    text = f.read()
colliding_files = set(re.findall(r'data/overgeared_epic_knights/recipe/[^\)\s]+', text))

# Base non-colliding recipes map
clean_base_map = {}
for k, v in active_recipes.items():
    if k[1] not in colliding_files:
        clean_base_map[k] = v

print(f"Non-colliding base recipes: {len(clean_base_map)}")

# Helper to check if a proposed set of 30 recipes has any collisions (internally or with clean_base_map)
def test_proposals(proposals):
    test_map = dict(clean_base_map)
    for rid, (pat, key, res_id) in proposals.items():
        test_map[('OEK', rid, res_id)] = {
            'pattern': pat,
            'key': key,
            'result': {'id': res_id}
        }
    colls = check_all_collisions(test_map)
    return colls

# Propose exact recipes for the 30 files
# Map: file_path -> (pattern, key, result_id)
proposals = {}

# 1. gold_plate (1 file)
proposals['data/overgeared_epic_knights/recipe/forging/plate/gold_plate.json'] = (
    ['#'],
    {'#': {'tag': 'c:ingots/gold'}},
    'overgeared_epic_knights:gold_plate'
)

# 2. pike_blade (4 files)
proposals['data/overgeared_epic_knights/recipe/forging/pike_blade/copper_pike_blade.json'] = (
    ['N', 'I'],
    {'N': {'item': 'overgeared:copper_nugget'}, 'I': {'item': 'overgeared:heated_copper_ingot'}},
    'overgeared_epic_knights:copper_pike_blade'
)
proposals['data/overgeared_epic_knights/recipe/forging/pike_blade/iron_pike_blade.json'] = (
    ['N', 'I'],
    {'N': {'item': 'minecraft:iron_nugget'}, 'I': {'item': 'overgeared:heated_iron_ingot'}},
    'overgeared_epic_knights:iron_pike_blade'
)
proposals['data/overgeared_epic_knights/recipe/forging/pike_blade/steel_pike_blade.json'] = (
    ['N', 'I'],
    {'N': {'item': 'overgeared:steel_nugget'}, 'I': {'item': 'overgeared:heated_steel_ingot'}},
    'overgeared_epic_knights:steel_pike_blade'
)
proposals['data/overgeared_epic_knights/recipe/forging/pike_blade/gold_pike_blade.json'] = (
    ['N', 'I'],
    {'N': {'item': 'minecraft:gold_nugget'}, 'I': {'tag': 'c:ingots/gold'}},
    'overgeared_epic_knights:gold_pike_blade'
)

# 3. stylet_blade (4 files)
proposals['data/overgeared_epic_knights/recipe/forging/stylet_blade/copper_stylet_blade.json'] = (
    ['N', 'N'],
    {'N': {'item': 'overgeared:copper_nugget'}},
    'overgeared_epic_knights:copper_stylet_blade'
)
proposals['data/overgeared_epic_knights/recipe/forging/stylet_blade/iron_stylet_blade.json'] = (
    ['N', 'N'],
    {'N': {'item': 'minecraft:iron_nugget'}},
    'overgeared_epic_knights:iron_stylet_blade'
)
proposals['data/overgeared_epic_knights/recipe/forging/stylet_blade/steel_stylet_blade.json'] = (
    ['N', 'N'],
    {'N': {'item': 'overgeared:steel_nugget'}},
    'overgeared_epic_knights:steel_stylet_blade'
)
proposals['data/overgeared_epic_knights/recipe/forging/stylet_blade/gold_stylet_blade.json'] = (
    ['N', 'N'],
    {'N': {'item': 'minecraft:gold_nugget'}},
    'overgeared_epic_knights:gold_stylet_blade'
)

# 4. dagger_blade (1 file)
proposals['data/overgeared_epic_knights/recipe/addon/forging/dagger_blade/steel_dagger_blade.json'] = (
    ['I', 'N'],
    {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}},
    'overgeared_epic_knights:steel_dagger_blade'
)

# 5. bollock_dagger_blade (1 file)
proposals['data/overgeared_epic_knights/recipe/addon/forging/bollock_dagger_blade/steel_bollock_dagger_blade.json'] = (
    [' I ', 'N N'],
    {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}},
    'overgeared_epic_knights:steel_bollock_dagger_blade'
)

# 6. rondel_dagger_blade (1 file)
proposals['data/overgeared_epic_knights/recipe/addon/forging/rondel_dagger_blade/steel_rondel_dagger_blade.json'] = (
    ['I', 'P'],
    {'I': {'item': 'overgeared:heated_steel_ingot'}, 'P': {'item': 'overgeared:steel_plate'}},
    'overgeared_epic_knights:steel_rondel_dagger_blade'
)

# 7. short_spear_blade (1 file)
proposals['data/overgeared_epic_knights/recipe/addon/forging/short_spear_blade/steel_short_spear_blade.json'] = (
    ['N', 'I', 'N'],
    {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}},
    'overgeared_epic_knights:steel_short_spear_blade'
)

# 8. goedendag_blade (1 file)
proposals['data/overgeared_epic_knights/recipe/addon/forging/goedendag_blade/steel_goedendag_blade.json'] = (
    ['N', 'P'],
    {'N': {'item': 'overgeared:steel_nugget'}, 'P': {'item': 'overgeared:steel_plate'}},
    'overgeared_epic_knights:steel_goedendag_blade'
)

# 9. katzbalger_blade (3 files)
proposals['data/overgeared_epic_knights/recipe/forging/katzbalger_blade/copper_katzbalger_blade.json'] = (
    ['N ', ' I', ' I'],
    {'N': {'item': 'overgeared:copper_nugget'}, 'I': {'item': 'overgeared:heated_copper_ingot'}},
    'overgeared_epic_knights:copper_katzbalger_blade'
)
proposals['data/overgeared_epic_knights/recipe/forging/katzbalger_blade/iron_katzbalger_blade.json'] = (
    ['N ', ' I', ' I'],
    {'N': {'item': 'minecraft:iron_nugget'}, 'I': {'item': 'overgeared:heated_iron_ingot'}},
    'overgeared_epic_knights:iron_katzbalger_blade'
)
proposals['data/overgeared_epic_knights/recipe/forging/katzbalger_blade/steel_katzbalger_blade.json'] = (
    ['N ', ' I', ' I'],
    {'N': {'item': 'overgeared:steel_nugget'}, 'I': {'item': 'overgeared:heated_steel_ingot'}},
    'overgeared_epic_knights:steel_katzbalger_blade'
)

# 10. lochaberaxe_blade (3 files)
proposals['data/overgeared_epic_knights/recipe/forging/lochaberaxe_blade/copper_lochaberaxe_blade.json'] = (
    ['N#', '##'],
    {'N': {'item': 'overgeared:copper_nugget'}, '#': {'item': 'overgeared:heated_copper_ingot'}},
    'overgeared_epic_knights:copper_lochaberaxe_blade'
)
proposals['data/overgeared_epic_knights/recipe/forging/lochaberaxe_blade/iron_lochaberaxe_blade.json'] = (
    ['N#', '##'],
    {'N': {'item': 'minecraft:iron_nugget'}, '#': {'item': 'overgeared:heated_iron_ingot'}},
    'overgeared_epic_knights:iron_lochaberaxe_blade'
)
proposals['data/overgeared_epic_knights/recipe/forging/lochaberaxe_blade/steel_lochaberaxe_blade.json'] = (
    ['N#', '##'],
    {'N': {'item': 'overgeared:steel_nugget'}, '#': {'item': 'overgeared:heated_steel_ingot'}},
    'overgeared_epic_knights:steel_lochaberaxe_blade'
)

# 11. heavymace_blade (3 files)
proposals['data/overgeared_epic_knights/recipe/forging/heavymace_blade/copper_heavymace_blade.json'] = (
    ['###', ' # '],
    {'#': {'item': 'overgeared:heated_copper_ingot'}},
    'overgeared_epic_knights:copper_heavymace_blade'
)
proposals['data/overgeared_epic_knights/recipe/forging/heavymace_blade/iron_heavymace_blade.json'] = (
    ['###', ' # '],
    {'#': {'item': 'overgeared:heated_iron_ingot'}},
    'overgeared_epic_knights:iron_heavymace_blade'
)
proposals['data/overgeared_epic_knights/recipe/forging/heavymace_blade/steel_heavymace_blade.json'] = (
    ['###', ' # '],
    {'#': {'item': 'overgeared:heated_steel_ingot'}},
    'overgeared_epic_knights:steel_heavymace_blade'
)

# 12. heavy_crossbow_prodd (1 file)
proposals['data/overgeared_epic_knights/recipe/forging/heavy_crossbow_prodd/steel_heavy_crossbow_prodd.json'] = (
    ['# #', ' # '],
    {'#': {'item': 'overgeared:heated_steel_ingot'}},
    'overgeared_epic_knights:steel_heavy_crossbow_prodd'
)

# 13. francisca_axe_blade (1 file)
proposals['data/overgeared_epic_knights/recipe/addon/forging/francisca_axe_blade/steel_francisca_axe_blade.json'] = (
    ['II', 'N '],
    {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}},
    'overgeared_epic_knights:steel_francisca_axe_blade'
)

# 14. shortsword_blade (1 file)
proposals['data/overgeared_epic_knights/recipe/forging/shortsword_blade/steel_shortsword_blade.json'] = (
    [' #', '# '],
    {'#': {'item': 'overgeared:heated_steel_ingot'}},
    'overgeared_epic_knights:steel_shortsword_blade'
)

# 15. short_seax_blade (1 file)
proposals['data/overgeared_epic_knights/recipe/addon/forging/short_seax_blade/steel_short_seax_blade.json'] = (
    ['I ', ' I', ' N'],
    {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}},
    'overgeared_epic_knights:steel_short_seax_blade'
)

# 16. war_hammer_blade (1 file)
proposals['data/overgeared_epic_knights/recipe/addon/forging/war_hammer_blade/steel_war_hammer_blade.json'] = (
    ['IN', ' I'],
    {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}},
    'overgeared_epic_knights:steel_war_hammer_blade'
)

# 17. boar_spear_blade (1 file)
proposals['data/overgeared_epic_knights/recipe/addon/forging/boar_spear_blade/steel_boar_spear_blade.json'] = (
    [' I ', 'NIN'],
    {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}},
    'overgeared_epic_knights:steel_boar_spear_blade'
)

# 18. parrying_dagger_blade (1 file)
proposals['data/overgeared_epic_knights/recipe/addon/forging/parrying_dagger_blade/steel_parrying_dagger_blade.json'] = (
    ['NI', ' N'],
    {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}},
    'overgeared_epic_knights:steel_parrying_dagger_blade'
)

print(f"Total proposals defined: {len(proposals)}")
assert len(proposals) == 30, f"Expected 30 proposals, got {len(proposals)}"

colls = test_proposals(proposals)
print(f"Collisions with proposed recipes: {len(colls)}")
for k1, k2, c in colls:
    print(f"  COLLISION: [{k1[0]}] {k1[2]} ({k1[1]}) <--> [{k2[0]}] {k2[2]} ({k2[1]})")
