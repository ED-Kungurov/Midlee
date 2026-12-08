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

jar = 'mods/knightsheraldry-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if 'models/item/' in name and name.endswith('.json'):
            item_id = 'knightsheraldry:' + name.split('/')[-1].replace('.json', '')
            if 'plate' in item_id or 'gambeson' in item_id or 'hauberk' in item_id or 'brigandine' in item_id or 'cuirass' in item_id:
                if item_id not in removed_items and not item_id.endswith('_ignited'):
                    print(item_id)

