import zipfile, subprocess, re

jar_path = 'mods/compatdelight-1.0.1.1.jar'

# Let's find all item models in assets/compatdelight/models/item/
items = set()
with zipfile.ZipFile(jar_path, 'r') as z:
    for f in z.namelist():
        if f.startswith('assets/compatdelight/models/item/'):
            name = f.replace('assets/compatdelight/models/item/', '').replace('.json', '')
            items.add('compatdelight:' + name)
        elif f.startswith('assets/compatdelight/models/block/'):
            name = f.replace('assets/compatdelight/models/block/', '').replace('.json', '')
            items.add('compatdelight:' + name)

print(f'Total item/block models in compatdelight: {len(items)}')

# Naturalist items
nat_items = {
    'compatdelight:duck_soup',
    'compatdelight:piece_of_cattail',
    'compatdelight:cut_bass',
    'compatdelight:cut_catfish',
    'compatdelight:cut_cooked_bass',
    'compatdelight:cut_cooked_butterfly',
    'compatdelight:cut_cooked_caterpillar',
    'compatdelight:cut_cooked_catfish',
    'compatdelight:cut_cooked_duck',
    'compatdelight:cut_cooked_lizard',
    'compatdelight:cut_cooked_venison',
    'compatdelight:cut_duck',
    'compatdelight:cut_lizard_tail',
    'compatdelight:cut_venison'
}

print(f'Naturalist items count: {len(nat_items)}')
non_nat_items = sorted(list(items - nat_items))
print(f'Non-Naturalist items in compatdelight: {len(non_nat_items)}')
