import zipfile, subprocess, re

jar_path = 'mods/compatdelight-1.0.1.1.jar'
feature_classes = [
    'net/fixerlink/compatdelight/compat/mod/bamboodelight/item/BambooModItems.class',
    'net/fixerlink/compatdelight/compat/mod/bamboodelight/block/BambooModBlocks.class',
    'net/fixerlink/compatdelight/compat/mod/voiddelight/item/VoidModItems.class',
    'net/fixerlink/compatdelight/compat/mod/coraldelight/item/CoralModItems.class',
    'net/fixerlink/compatdelight/compat/mod/cavesdelight/item/CavesModItems.class',
    'net/fixerlink/compatdelight/compat/mod/bossdelight/item/BossMobModItems.class',
    'net/fixerlink/compatdelight/compat/mod/flowerdelight/item/FlowerModItems.class',
    'net/fixerlink/compatdelight/compat/mod/naturedelight/item/NatureModItems.class',
    'net/fixerlink/compatdelight/compat/mod/sweetdelight/item/SweetModItems.class',
    'net/fixerlink/compatdelight/compat/mod/ingredientsdelight/item/IngredientsModItems.class',
    'net/fixerlink/compatdelight/compat/mod/vegetablesdelight/item/VegetablesModItems.class',
    'net/fixerlink/compatdelight/compat/mod/vegetablesdelight/block/VegetablesModBlocks.class',
]

feature_items = set()
with zipfile.ZipFile(jar_path, 'r') as z:
    for cls in feature_classes:
        z.extract(cls, 'scratch')
        res = subprocess.run(['javap', '-p', '-c', 'scratch/' + cls], capture_output=True, text=True)
        for line in res.stdout.splitlines():
            m = re.search(r'ldc\s+#\d+\s+//\s+String\s+([a-z0-9_]+)', line)
            if m:
                val = m.group(1)
                if val not in ['compatdelight', 'minecraft', 'farmersdelight']:
                    feature_items.add('compatdelight:' + val)

print(f'Total items in built-in feature packs: {len(feature_items)}')
print(sorted(list(feature_items)))
