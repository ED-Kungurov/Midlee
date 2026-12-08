import os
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

print(f"Loaded {len(removed_items)} removed items.")

mods = {
    'create': 'mods/create-1.21.1-6.0.10.jar',
    'irons_artifice': 'mods/irons_artifice-1.21.1-1.1.1.jar',
    'mowziesmobs': 'mods/mowziesmobs-1.21.1-1.8.2.jar',
    'block_factorys_bosses': 'mods/block_factorys_bosses-2.1.2-neo-1.21.1.jar',
    'overgeared': 'mods/overgeared-neoforge-1.21.1-1.6.20.jar'
}

# Load base advancements from JARs
all_advancements = {}
for mod_id, jar_path in mods.items():
    with zipfile.ZipFile(jar_path) as z:
        for name in z.namelist():
            if name.startswith(f'data/{mod_id}/advancement/') and name.endswith('.json'):
                adv_id = name.replace(f'data/{mod_id}/advancement/', f'{mod_id}:').replace('.json', '')
                try:
                    all_advancements[adv_id] = json.loads(z.read(name).decode('utf-8'))
                except Exception as e:
                    print(f"Error reading {name} from {jar_path}: {e}")

# Also load vanilla from client jar
mc_jar = r'c:\Users\1\AppData\Roaming\Hearth\meta\libraries\net\minecraft\client\1.21.1-20240808.144430\client-1.21.1-20240808.144430-extra.jar'
with zipfile.ZipFile(mc_jar) as z:
    for name in z.namelist():
        if name.startswith('data/minecraft/advancement/') and name.endswith('.json'):
            adv_id = name.replace('data/minecraft/advancement/', 'minecraft:').replace('.json', '')
            try:
                all_advancements[adv_id] = json.loads(z.read(name).decode('utf-8'))
            except Exception as e:
                pass

print(f"Loaded {len(all_advancements)} base advancements.")

# Apply overrides from kubejs/data
override_count = 0
for root, dirs, files in os.walk('kubejs/data'):
    for file in files:
        if file.endswith('.json') and 'advancement' in root:
            full_path = os.path.join(root, file)
            # determine adv_id
            # e.g. kubejs/data/create/advancement/foo.json -> create:foo
            # kubejs/data/minecraft/advancement/story/foo.json -> minecraft:story/foo
            rel = os.path.relpath(full_path, 'kubejs/data')
            parts = rel.replace('\\', '/').split('/')
            mod = parts[0]
            sub = '/'.join(parts[2:]).replace('.json', '')
            adv_id = f"{mod}:{sub}"
            with open(full_path, 'r', encoding='utf-8') as f:
                override_data = json.load(f)
            all_advancements[adv_id] = override_data
            override_count += 1

print(f"Applied {override_count} overrides from kubejs/data.")

# Validate all display advancements for target mods
errors = []
warnings = []

for mod in ['create', 'irons_artifice', 'mowziesmobs', 'block_factorys_bosses', 'overgeared', 'minecraft']:
    mod_advs = {k: v for k, v in all_advancements.items() if k.startswith(f"{mod}:")}
    display_advs = {k: v for k, v in mod_advs.items() if 'display' in v}
    print(f"\n--- Mod: {mod} ({len(display_advs)} display advancements) ---")
    
    for adv_id, data in display_advs.items():
        icon = data['display'].get('icon', {}).get('id', '')
        if icon in removed_items:
            errors.append(f"[{adv_id}] Icon '{icon}' is in REMOVED_ITEMS!")
        
        parent = data.get('parent')
        if parent:
            if parent not in all_advancements:
                errors.append(f"[{adv_id}] Parent '{parent}' does not exist!")
            elif 'display' not in all_advancements[parent]:
                errors.append(f"[{adv_id}] Parent '{parent}' has NO display (is hidden/disabled)!")
        
        # Check criteria
        raw_crit = json.dumps(data.get('criteria', {}))
        for r in removed_items:
            if r in raw_crit:
                errors.append(f"[{adv_id}] Criteria references removed item '{r}'!")
        
        print(f"  OK: {adv_id} (parent: {parent}, icon: {icon})")

print("\n" + "="*50)
if errors:
    print(f"FAILED WITH {len(errors)} ERRORS:")
    for err in errors:
        print(f"  ERROR: {err}")
else:
    print("ALL TARGET ADVANCEMENT TREES ARE 100% VALID!")


