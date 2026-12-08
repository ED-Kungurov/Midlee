import zipfile, subprocess, re

jar = 'mods/compatdelight-1.0.1.1.jar'
registered = set()

# Inspect all *ModItems.class and *ModBlocks.class
with zipfile.ZipFile(jar, 'r') as z:
    for f in z.namelist():
        if f.endswith('ModItems.class') or f.endswith('ModBlocks.class'):
            data = z.read(f)
            # Find all DeferredItem and DeferredBlock registrations
            z.extract(f, 'scratch')
            res = subprocess.run(['javap', '-p', '-c', 'scratch/' + f], capture_output=True, text=True)
            for line in res.stdout.splitlines():
                m = re.search(r'ldc\s+#\d+\s+//\s+String\s+([a-z0-9_]+)', line)
                if m:
                    val = m.group(1)
                    if val not in ['compatdelight', 'minecraft', 'farmersdelight']:
                        registered.add('compatdelight:' + val)

print(f'Total registered items/blocks in compatdelight across all classes: {len(registered)}')

# Separate naturalist vs non-naturalist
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

print('Naturalist registered items:', len(nat_items))
non_nat = registered - nat_items
print('Non-Naturalist registered items:', len(non_nat))
