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

print("--- MOWZIES MOBS ---")
jar = 'mods/mowziesmobs-1.21.1-1.8.2.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if name.startswith('data/mowziesmobs/advancement/') and name.endswith('.json'):
            data = json.loads(z.read(name).decode('utf-8'))
            adv_id = name.replace('data/mowziesmobs/advancement/', 'mowziesmobs:').replace('.json', '')
            icon = data.get('display', {}).get('icon', {}).get('id', '')
            parent = data.get('parent')
            crit = json.dumps(data.get('criteria', {}))
            rem_crit = [r for r in removed_items if r in crit]
            print(f"{adv_id} | icon: {icon} (rem: {icon in removed_items}) | parent: {parent} | rem_crit: {rem_crit}")
            if 'display' in data:
                print(f"   display title: {data['display'].get('title')}")

print("\n--- BOSSES RISE ---")
jar = 'mods/block_factorys_bosses-2.1.2-neo-1.21.1.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if name.startswith('data/block_factorys_bosses/advancement/') and name.endswith('.json'):
            data = json.loads(z.read(name).decode('utf-8'))
            adv_id = name.replace('data/block_factorys_bosses/advancement/', 'block_factorys_bosses:').replace('.json', '')
            icon = data.get('display', {}).get('icon', {}).get('id', '')
            parent = data.get('parent')
            crit = json.dumps(data.get('criteria', {}))
            rem_crit = [r for r in removed_items if r in crit]
            print(f"{adv_id} | icon: {icon} (rem: {icon in removed_items}) | parent: {parent} | rem_crit: {rem_crit}")
            if 'display' in data:
                print(f"   display title: {data['display'].get('title')}")

