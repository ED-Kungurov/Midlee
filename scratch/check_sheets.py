import zipfile
import glob
import os

items = set()
for jar in glob.glob('mods/*.jar'):
    try:
        with zipfile.ZipFile(jar) as z:
            for name in z.namelist():
                if name.startswith('data/') and '/items/' in name:
                    pass
                # or check models/item
                if name.startswith('assets/') and '/models/item/' in name and name.endswith('.json'):
                    item_id = name.split('/models/item/')[1].replace('.json', '')
                    mod_id = name.split('/')[1]
                    if 'plate' in item_id or 'sheet' in item_id:
                        items.add(f"{mod_id}:{item_id}")
    except Exception:
        pass

for i in sorted(items):
    print(i)

