import zipfile, json

jar = 'mods/overgeared_epic_knights-1.21.1-1.1.1.jar'
with zipfile.ZipFile(jar) as z:
    for name in z.namelist():
        if 'forging' in name and name.endswith('.json'):
            for target in ['pike_blade', 'stylet_blade', 'katzbalger_blade', 'lochaberaxe_blade', 'heavymace_blade', 'shortsword_blade', 'heavy_crossbow_prodd']:
                if target in name and ('steel_' in name or 'iron_' in name):
                    data = json.loads(z.read(name).decode('utf-8'))
                    print(f"{name}:")
                    print(f"  Pattern: {data.get('pattern')}")
                    print(f"  Key: {data.get('key')}")
                    break

