import zipfile, json

jar = 'mods/overgeared_epic_knights-1.21.1-1.1.1.jar'
with zipfile.ZipFile(jar) as z:
    for target in ['pike_blade', 'stylet_blade', 'katzbalger_blade', 'lochaberaxe_blade', 'heavymace_blade']:
        for n in z.namelist():
            if target in n and n.endswith('.json') and 'recipe/forging' in n and 'iron_' in n:
                data = json.loads(z.read(n).decode('utf-8'))
                print(f"JAR {n}:")
                print(f"  requires_blueprint: {data.get('requires_blueprint')}")
                print(f"  blueprint: {data.get('blueprint')}")

