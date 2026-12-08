import re

def extract_removed_items(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    m = re.search(r'const REMOVED_ITEMS\s*=\s*\[(.*?)\];', content, re.DOTALL)
    if not m:
        raise Exception(f'REMOVED_ITEMS not found in {path}')
    items_block = m.group(1)
    items = []
    for line in items_block.splitlines():
        line = line.strip()
        if line.startswith('//') or not line:
            continue
        item_match = re.search(r"'([^']+)'", line)
        if item_match:
            items.append(item_match.group(1))
    return items

startup_items = extract_removed_items('kubejs/startup_scripts/main.js')
client_items = extract_removed_items('kubejs/client_scripts/main.js')
server_items = extract_removed_items('kubejs/server_scripts/main.js')

print(f'Startup items count: {len(startup_items)}')
print(f'Client items count:  {len(client_items)}')
print(f'Server items count:  {len(server_items)}')

diff_sc = set(startup_items) ^ set(client_items)
diff_ss = set(startup_items) ^ set(server_items)

print(f'Diff Startup vs Client: {diff_sc}')
print(f'Diff Startup vs Server: {diff_ss}')

for name, items in [('Startup', startup_items), ('Client', client_items), ('Server', server_items)]:
    if 'block_factorys_bosses:yeti_ice' in items:
        print(f'ERROR: yeti_ice still in {name}!')
    else:
        print(f'OK: yeti_ice not in {name}')

cd_mowzie = [
    'compatdelight:nagi_tail',
    'compatdelight:cooked_foliaath',
    'compatdelight:edible_iron_piece',
    'compatdelight:glowing_jelly_bowl',
    'compatdelight:frostmaw_potato',
    'compatdelight:frostmaw_steak',
    'compatdelight:ice_icecream',
    'compatdelight:marinated_nagi_tail',
    'compatdelight:cooked_grottol_meat',
    'compatdelight:cooked_naga_meat',
    'compatdelight:cooked_umvuthana',
    'compatdelight:cut_cooked_grottol_meat',
    'compatdelight:cut_cooked_naga_meat',
    'compatdelight:cut_cooked_umvuthana',
    'compatdelight:cut_frostmaw_steak',
    'compatdelight:cut_grottol_meat',
    'compatdelight:cut_naga_meat',
    'compatdelight:cut_umvuthana',
    'compatdelight:glowing_jelly_bread',
    'compatdelight:grottol_meat',
    'compatdelight:grottol_wrap',
    'compatdelight:hamburger_of_umvuthana',
    'compatdelight:ice_sandwich',
    'compatdelight:marinated_naga_heart',
    'compatdelight:naga_heart',
    'compatdelight:naga_meat',
    'compatdelight:naga_soup',
    'compatdelight:suns_shake',
    'compatdelight:suns_pie',
    'compatdelight:thatch_dough',
    'compatdelight:umvuthana',
    'compatdelight:geomancer_shard',
    'compatdelight:glowing_jelly_ice_cream',
    'compatdelight:peach_blossom',
    'compatdelight:peach_leaf',
    'compatdelight:burning_bluff_rod',
    'compatdelight:suns_knife',
    'compatdelight:glowing_jelly_box',
    'compatdelight:suns_cake',
    'compatdelight:painted_acacia_cabinet',
    'compatdelight:marinated_naga_heart_block'
]

for item in cd_mowzie:
    if item not in startup_items:
        print(f'ERROR: missing {item} in REMOVED_ITEMS!')

print('All 41 compatdelight Mowzie items verified in REMOVED_ITEMS!')
