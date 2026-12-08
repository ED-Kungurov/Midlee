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

jar = 'mods/create-1.21.1-6.0.10.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if name.startswith('data/create/advancement/') and name.endswith('.json'):
            data = json.loads(z.read(name).decode('utf-8'))
            if 'display' not in data:
                continue
            adv_id = name.replace('data/create/advancement/', 'create:').replace('.json', '')
            icon = data['display'].get('icon', {}).get('id', '')
            parent = data.get('parent')
            title = data['display'].get('title', {}).get('translate', '')
            raw = json.dumps(data)
            direct_removed = [r for r in removed_items if r in raw]
            print(f"ID: {adv_id}")
            print(f"  Title: {title}")
            print(f"  Parent: {parent}")
            print(f"  Icon: {icon} (removed: {icon in removed_items})")
            print(f"  Direct removed refs: {direct_removed}")

