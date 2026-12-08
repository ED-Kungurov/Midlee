import zipfile
import json

jar = 'mods/apple_cows-1.0.1+1.21.1-neoforge.jar'
with zipfile.ZipFile(jar) as z:
    for name in [
        'data/apple_cows/neoforge/biome_modifier/apple_cow_spawns.json',
        'data/apple_cows/neoforge/biome_modifier/golden_apple_cow_spawns.json',
        'data/apple_cows/neoforge/biome_modifier/enchanted_golden_apple_cow_spawns.json'
    ]:
        print(f"=== {name} ===")
        print(z.read(name).decode('utf-8'))

