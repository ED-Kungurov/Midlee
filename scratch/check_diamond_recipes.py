import os, zipfile, json

for root, dirs, files in os.walk('kubejs'):
    for f in files:
        p = os.path.join(root, f)
        with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
            c = fp.read()
            for t in ['diamond_shovel', 'diamond_axe', 'diamond_hoe', 'diamond_sword']:
                if t in c:
                    print(f"Found {t} in {p}")

with zipfile.ZipFile('mods/overgeared-neoforge-1.21.1-1.6.20.jar') as z:
    for n in z.namelist():
        if 'diamond' in n and 'recipe' in n:
            print("Overgeared recipe:", n)

