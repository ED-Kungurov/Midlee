import zipfile, glob, re

bfb_jars = glob.glob('mods/*boss*.jar') + glob.glob('mods/*factory*.jar')
print('Found jars:', bfb_jars)

jar_path = None
for j in bfb_jars:
    if 'block' in j.lower() or 'boss' in j.lower():
        jar_path = j
        break

print('Using jar:', jar_path)

valid_items = set()
with zipfile.ZipFile(jar_path, 'r') as z:
    for f in z.namelist():
        # Check assets/block_factorys_bosses/models/item/
        if f.startswith('assets/block_factorys_bosses/models/item/'):
            item_id = f.replace('assets/block_factorys_bosses/models/item/', '').replace('.json', '')
            valid_items.add('block_factorys_bosses:' + item_id)

print(f'Valid items in block_factorys_bosses: {len(valid_items)}')

# Now read REMOVED_ITEMS from startup_scripts/main.js
with open('kubejs/startup_scripts/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

bfb_in_removed = re.findall(r"'block_factorys_bosses:[^']+'", text)
bfb_in_removed = [x.strip("'") for x in bfb_in_removed]

print(f'block_factorys_bosses items in REMOVED_ITEMS: {len(bfb_in_removed)}')
for it in bfb_in_removed:
    if it not in valid_items:
        print(f'INVALID (DOES NOT EXIST): {it}')
    else:
        print(f'VALID: {it}')
