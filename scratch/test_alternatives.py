with open('scratch/test_candidates.py', 'r', encoding='utf-8') as f:
    code = f.read()
exec(compile(code, 'test_candidates.py', 'exec'))

# Check what patterns are available for heavymace_blade (3 ingots or 2 ingots + nugget/plate)
# and francisca_axe_blade
def try_alternatives():
    print("Testing alternatives for heavymace_blade...")
    mace_candidates = [
        (['###', ' # '], {'#': {'item': 'overgeared:heated_steel_ingot'}}), # T-shape top
        ([' # ', ' # ', ' # '], {'#': {'item': 'overgeared:heated_steel_ingot'}}), # 3 vertical
        ([' #', '##', '# '], {'#': {'item': 'overgeared:heated_steel_ingot'}}),
        (['# ', '##', ' #'], {'#': {'item': 'overgeared:heated_steel_ingot'}}),
        (['# #', '# #'], {'#': {'item': 'overgeared:heated_steel_ingot'}}),
        ([' #', '# ', ' #'], {'#': {'item': 'overgeared:heated_steel_ingot'}}),
        (['# ', ' #', '# '], {'#': {'item': 'overgeared:heated_steel_ingot'}}),
        (['N#N', ' # '], {'#': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}}),
        ([' # ', 'N#N'], {'#': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}}),
        (['N#', '#N'], {'#': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}}),
        (['#N', 'N#'], {'#': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}}),
    ]
    for pat, key in mace_candidates:
        test_map = dict(clean_base_map)
        test_map[('OEK', 'test_mace', 'test_mace')] = {'pattern': pat, 'key': key, 'result': {'id': 'test_mace'}}
        colls = check_all_collisions(test_map)
        mace_colls = [c for c in colls if c[0][2] == 'test_mace' or c[1][2] == 'test_mace']
        if not mace_colls:
            print(f"  FOUND VALID MACE PATTERN: {pat} with key {key}")

    print("\nTesting alternatives for francisca_axe_blade...")
    francisca_candidates = [
        (['I ', 'II'], {'I': {'item': 'overgeared:heated_steel_ingot'}}), # wait, let's test
        (['II', ' I'], {'I': {'item': 'overgeared:heated_steel_ingot'}}),
        (['II', 'I '], {'I': {'item': 'overgeared:heated_steel_ingot'}}),
        (['I', 'I', 'N'], {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}}),
        (['II', 'N '], {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}}),
        (['II', ' N'], {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}}),
        (['IN', 'I '], {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}}),
        (['NI', ' I'], {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}}),
        (['I ', 'IN'], {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}}),
    ]
    for pat, key in francisca_candidates:
        test_map = dict(clean_base_map)
        test_map[('OEK', 'test_francisca', 'test_francisca')] = {'pattern': pat, 'key': key, 'result': {'id': 'test_francisca'}}
        colls = check_all_collisions(test_map)
        f_colls = [c for c in colls if c[0][2] == 'test_francisca' or c[1][2] == 'test_francisca']
        if not f_colls:
            print(f"  FOUND VALID FRANCISCA PATTERN: {pat} with key {key}")

try_alternatives()

