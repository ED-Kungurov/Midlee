import zipfile
import glob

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

for jar in glob.glob('mods/*.jar'):
    with zipfile.ZipFile(jar) as z:
        for name in z.namelist():
            if 'models/item/' in name and 'shield' in name:
                item_id = jar.split('\\')[-1].split('-')[0] + ':' + name.split('/')[-1].replace('.json', '')
                if item_id not in removed_items:
                    print(item_id)

