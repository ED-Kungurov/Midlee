import json
import zipfile
import glob

# check vanilla and mods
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

armors_removed = [i for i in removed_items if 'chestplate' in i or 'helmet' in i or 'leggings' in i or 'boots' in i or 'armor' in i]
print(f"Removed armors: {len(armors_removed)}")

for jar in glob.glob('mods/*.jar'):
    try:
        with zipfile.ZipFile(jar) as z:
            for name in z.namelist():
                if 'advancement' in name and name.endswith('.json'):
                    data = json.loads(z.read(name).decode('utf-8'))
                    if 'display' not in data:
                        continue
                    raw = json.dumps(data)
                    found = [a for a in armors_removed if a in raw]
                    if found:
                        print(f"JAR: {jar} | Adv: {name} | Found: {found}")
    except Exception:
        pass

