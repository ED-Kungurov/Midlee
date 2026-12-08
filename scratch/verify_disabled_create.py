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

candidates_to_keep = {
    'root', 'andesite_alloy', 'andesite_casing', 'water_wheel', 'windmill', 'windmill_maxed',
    'shifting_gears', 'millstone', 'hand_crank_000', 'encased_fan', 'fan_processing',
    'lava_wheel_00000', 'stressometer', 'stressometer_maxed', 'mechanical_mixer', 'burner',
    'copper', 'copper_casing', 'brass', 'brass_casing', 'rose_quartz', 'haunted_bell',
    'chute', 'cardboard'
}

with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if name.startswith('data/create/advancement/') and name.endswith('.json'):
            adv_id = name.replace('data/create/advancement/', 'create:').replace('.json', '')
            data = json.loads(z.read(name).decode('utf-8'))
            if 'display' not in data:
                continue
            short_id = adv_id.replace('create:', '')
            if short_id not in candidates_to_keep:
                # check why it's not kept
                icon = data['display'].get('icon', {}).get('id', '')
                raw = json.dumps(data)
                rem_refs = [r for r in removed_items if r in raw]
                print(f"DISABLED: {short_id:<28} | icon: {icon:<32} | rem_refs: {rem_refs}")

