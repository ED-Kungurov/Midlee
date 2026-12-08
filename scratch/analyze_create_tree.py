import json
import zipfile

with open("kubejs/server_scripts/main.js", "r", encoding="utf-8") as f:
    lines = f.readlines()

removed_items = set()
for line in lines[3:875]:
    line = line.strip()
    if line.startswith("//"):
        continue
    if "'" in line:
        parts = line.split("'")
        if len(parts) >= 2:
            removed_items.add(parts[1])

print(f"Total removed items: {len(removed_items)}")

jar_path = 'mods/create-1.21.1-6.0.10.jar'
advancements = {}

with zipfile.ZipFile(jar_path) as z:
    for name in z.namelist():
        if name.startswith('data/create/advancement/') and name.endswith('.json'):
            adv_id = name.replace('data/create/advancement/', 'create:').replace('.json', '')
            data = json.loads(z.read(name).decode('utf-8'))
            advancements[adv_id] = {
                'file': name,
                'data': data
            }

print(f"Total Create advancements: {len(advancements)}")

# Let's inspect each advancement
for adv_id, info in sorted(advancements.items()):
    data = info['data']
    has_display = 'display' in data
    parent = data.get('parent', None)
    raw = json.dumps(data)
    
    # check if icon is removed
    icon_id = data.get('display', {}).get('icon', {}).get('id', '') if has_display else ''
    icon_removed = icon_id in removed_items
    
    # check if any criteria references removed items
    crit_removed = [i for i in removed_items if i in json.dumps(data.get('criteria', {}))]
    
    # check title
    title = data.get('display', {}).get('title', '') if has_display else '(no display)'
    
    info['has_display'] = has_display
    info['parent'] = parent
    info['icon'] = icon_id
    info['icon_removed'] = icon_removed
    info['crit_removed'] = crit_removed
    info['impossible'] = icon_removed or len(crit_removed) > 0

print("\n--- Display Advancements with Direct Removed Items/Icons ---")
for adv_id, info in sorted(advancements.items()):
    if info['has_display'] and info['impossible']:
        print(f"{adv_id} | icon: {info['icon']} (removed: {info['icon_removed']}) | crit_removed: {info['crit_removed']} | parent: {info['parent']}")


