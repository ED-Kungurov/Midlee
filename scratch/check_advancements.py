import zipfile
import json
import re

# Load REMOVED_ITEMS
with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

m = re.search(r'const REMOVED_ITEMS = \[(.*?)\];', text, re.DOTALL)
removed_items = set()
if m:
    for item in re.findall(r"'([^']+)'", m.group(1)):
        removed_items.add(item)
print(f'Loaded {len(removed_items)} removed items')

mods = {
    'create': 'mods/create-1.21.1-6.0.10.jar',
    'irons_artifice': 'mods/irons_artifice-1.21.1-1.1.1.jar',
    'mowziesmobs': 'mods/mowziesmobs-1.21.1-1.8.2.jar',
    'block_factorys_bosses': 'mods/block_factorys_bosses-2.1.2-neo-1.21.1.jar',
    'overgeared': 'mods/overgeared-neoforge-1.21.1-1.6.20.jar'
}

for mod_name, jar_path in mods.items():
    print(f'=== {mod_name} ===')
    with zipfile.ZipFile(jar_path) as z:
        for name in z.namelist():
            if 'advancement' in name and name.endswith('.json'):
                try:
                    data = json.loads(z.read(name).decode('utf-8'))
                    if 'display' in data:
                        icon = data['display'].get('icon', {}).get('id', '')
                        title = data['display'].get('title', '')
                        parent = data.get('parent', 'ROOT')
                        raw_str = json.dumps(data)
                        matched_removed = [item for item in removed_items if item in raw_str]
                        if matched_removed or icon in removed_items:
                            print(f'  [IMPOSSIBLE/REMOVED] {name}')
                            print(f'     Title: {title}')
                            print(f'     Parent: {parent}')
                            print(f'     Icon: {icon} (icon removed: {icon in removed_items})')
                            print(f'     Matched removed: {matched_removed}')
                except Exception as e:
                    pass

