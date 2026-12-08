import zipfile

for mod, jar in [('knightsheraldry', 'mods/knightsheraldry-neoforge-1.21.1-1.2.0.jar')]:
    with zipfile.ZipFile(jar) as z:
        armors = [name.split('/')[-1].replace('.json', '') for name in z.namelist() if 'models/item/' in name]
        print(f"{mod} items ({len(armors)}):")
        print(armors[:30])

