import json
import zipfile
import re

removed_items = set()
with open('scratch/all_removed_items.txt', 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if line.startswith("'") and line.endswith("',"):
            item = line[1:-2]
            removed_items.add(item)
        elif line.startswith("'") and line.endswith("'"):
            item = line[1:-1]
            removed_items.add(item)

print(f'Total parsed removed items: {len(removed_items)}')

mods = {
    'overgeared': 'mods/overgeared-neoforge-1.21.1-1.6.20.jar',
    'irons_artifice': 'mods/irons_artifice-1.21.1-1.1.1.jar',
    'mowziesmobs': 'mods/mowziesmobs-1.21.1-1.8.2.jar',
    'block_factorys_bosses': 'mods/block_factorys_bosses-2.1.2-neo-1.21.1.jar',
    'create': 'mods/create-1.21.1-6.0.10.jar'
}

for mod_name, jar_path in mods.items():
    print(f'\n==================== {mod_name} ====================')
    with zipfile.ZipFile(jar_path) as z:
        for name in sorted(z.namelist()):
            if 'advancement' in name and name.endswith('.json'):
                try:
                    data = json.loads(z.read(name).decode('utf-8'))
                    if 'display' not in data:
                        continue
                    
                    raw_str = json.dumps(data)
                    icon = data['display'].get('icon', {}).get('id', '')
                    title = data['display'].get('title', '')
                    parent = data.get('parent', 'ROOT')
                    
                    # find all removed items in this advancement
                    found_removed = [i for i in removed_items if i in raw_str]
                    
                    if found_removed or icon in removed_items:
                        print(f'ADV: {name}')
                        print(f'  Title: {title}')
                        print(f'  Parent: {parent}')
                        print(f'  Icon: {icon} (removed: {icon in removed_items})')
                        print(f'  Removed items referenced: {found_removed}')
                        crit = data.get("criteria", {})
                        print(f'  Criteria: {crit}')
                except Exception as e:
                    pass
