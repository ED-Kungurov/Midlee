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

jar = r'c:\Users\1\AppData\Roaming\Hearth\meta\libraries\net\minecraft\client\1.21.1-20240808.144430\client-1.21.1-20240808.144430-extra.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if name.startswith('data/minecraft/advancement/') and name.endswith('.json'):
            data = json.loads(z.read(name).decode('utf-8'))
            if 'display' not in data:
                continue
            raw = json.dumps(data)
            found = [r for r in removed_items if r in raw]
            if found:
                print(f"VANILLA: {name}")
                print(f"  Title: {data['display'].get('title')}")
                print(f"  Icon: {data['display'].get('icon', {}).get('id')}")
                print(f"  Parent: {data.get('parent')}")
                print(f"  Found removed: {found}")

