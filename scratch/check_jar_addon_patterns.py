import zipfile, json

jar = 'mods/overgeared_epic_knights-1.21.1-1.1.1.jar'
with zipfile.ZipFile(jar) as z:
    for target in ['dagger_blade', 'rondel_dagger_blade', 'bollock_dagger_blade', 'goedendag_blade', 'short_spear_blade', 'boar_spear_blade', 'parrying_dagger_blade']:
        for n in z.namelist():
            if target in n and n.endswith('.json') and 'forging' in n:
                data = json.loads(z.read(n).decode('utf-8'))
                print(f"JAR {n}:")
                print(f"  pattern: {data.get('pattern')}")
                print(f"  key: {data.get('key')}")

