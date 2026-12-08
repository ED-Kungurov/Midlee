import zipfile
import json

jar = 'mods/knightsheraldry-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if name.startswith('data/knightsheraldry/worldgen/structure_set/') and name.endswith('.json'):
            print(f"=== {name} ===")
            print(z.read(name).decode('utf-8'))
        if name.startswith('data/knightsheraldry/tags/worldgen/biome/has_structure/') and name.endswith('.json'):
            print(f"=== {name} ===")
            print(z.read(name).decode('utf-8'))
        if name.startswith('data/knightsheraldry/worldgen/structure/') and name.endswith('.json'):
            print(f"=== {name} ===")
            print(z.read(name).decode('utf-8'))

