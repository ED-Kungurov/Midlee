import subprocess, zipfile, re

jar_path = 'mods/compatdelight-1.0.1.1.jar'

# Let's extract and javap all ModItems and ModBlocks in compatdelight
items = set()
with zipfile.ZipFile(jar_path, 'r') as z:
    for f in z.namelist():
        if f.endswith('ModItems.class') or f.endswith('ModBlocks.class'):
            data = z.read(f)
            # find strings in bytecode
            # in DeferredRegister.register("name", ...) the string constant is the name
            # let's extract strings
            extracted = subprocess.run(['javap', '-p', '-c', '-cp', jar_path, f.replace('.class', '')], capture_output=True, text=True)
            for line in extracted.stdout.splitlines():
                m = re.search(r'ldc\s+#\d+\s+//\s+String\s+([a-z0-9_]+)', line)
                if m:
                    val = m.group(1)
                    if val not in ['compatdelight', 'minecraft', 'farmersdelight']:
                        items.add(val)

print(f'Total item/block ids found: {len(items)}')

# Separate naturalist vs non-naturalist
nat_items = [
    'duck_soup', 'piece_of_cattail', 'cut_bass', 'cut_catfish',
    'cut_cooked_bass', 'cut_cooked_butterfly', 'cut_cooked_caterpillar',
    'cut_cooked_catfish', 'cut_cooked_duck', 'cut_cooked_lizard',
    'cut_cooked_venison', 'cut_duck', 'cut_lizard_tail', 'cut_venison'
]

mowzie_items = []
other_items = []

# Mowzie items from MowziesMobsModItems and MowziesMobsModBlocks
mowzie_classes = [
    'net.fixerlink.compatdelight.compat.mowziesdelight.item.MowziesMobsModItems',
    'net.fixerlink.compatdelight.compat.mowziesdelight.block.MowziesMobsModBlocks'
]
mowzie_set = set()
for cls in mowzie_classes:
    res = subprocess.run(['javap', '-p', '-c', '-cp', jar_path, cls], capture_output=True, text=True)
    for line in res.stdout.splitlines():
        m = re.search(r'ldc\s+#\d+\s+//\s+String\s+([a-z0-9_]+)', line)
        if m:
            val = m.group(1)
            if val not in ['compatdelight', 'minecraft', 'farmersdelight']:
                mowzie_set.add(val)

print('Mowzie items count:', len(mowzie_set))
print('Mowzie items:', sorted(list(mowzie_set)))
