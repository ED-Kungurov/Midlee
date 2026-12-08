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

jar_path = 'mods/create-1.21.1-6.0.10.jar'
with zipfile.ZipFile(jar_path) as z:
    for adv_id in [
        'brass', 'brass_casing', 'burner', 'cardboard', 'chocolate_bucket', 'chute', 'compacting',
        'copper', 'copper_casing', 'encased_fan', 'fan_processing', 'hand_crank_000', 'haunted_bell',
        'honey_drain', 'lava_wheel_00000', 'mechanical_mixer', 'rose_quartz', 'stressometer',
        'stressometer_maxed', 'water_supply'
    ]:
        data = json.loads(z.read(f'data/create/advancement/{adv_id}.json').decode('utf-8'))
        icon = data.get('display', {}).get('icon', {}).get('id', '')
        crit = json.dumps(data.get('criteria', {}))
        
        has_rem_icon = icon in removed_items
        has_rem_crit = [r for r in removed_items if r in crit]
        parent = data.get('parent')
        print(f"create:{adv_id}")
        print(f"  Parent: {parent}")
        print(f"  Icon: {icon} (removed: {has_rem_icon})")
        print(f"  Crit removed: {has_rem_crit}")
        print(f"  Criteria details: {data.get('criteria')}")

