import zipfile, re

with zipfile.ZipFile('mods/overgeared-neoforge-1.21.1-1.6.20.jar') as z:
    for n in z.namelist():
        if n.startswith('assets/overgeared/models/item/') and n.endswith('.json'):
            item_name = n.replace('assets/overgeared/models/item/', '').replace('.json', '')
            if any(k in item_name for k in ['nugget', 'plate', 'rod', 'stick', 'ingot']):
                print(f"OG item: overgeared:{item_name}")

with zipfile.ZipFile('mods/overgeared_epic_knights-1.21.1-1.1.1.jar') as z:
    for n in z.namelist():
        if n.startswith('assets/overgeared_epic_knights/models/item/') and n.endswith('.json'):
            item_name = n.replace('assets/overgeared_epic_knights/models/item/', '').replace('.json', '')
            if any(k in item_name for k in ['nugget', 'plate', 'rod', 'stick', 'ingot', 'part']):
                print(f"OEK item: overgeared_epic_knights:{item_name}")

