import zipfile

jar = 'mods/create-1.21.1-6.0.10.jar'
with zipfile.ZipFile(jar) as z:
    for name in [
        'data/create/worldgen/configured_feature/striated_ores_overworld.json',
        'data/create/worldgen/placed_feature/striated_ores_overworld.json'
    ]:
        print(f"=== {name} ===")
        print(z.read(name).decode('utf-8'))

