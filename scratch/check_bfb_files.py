import json

for path in [
    'kubejs/data/block_factorys_bosses/worldgen/structure_set/kraken_ship.json',
    'kubejs/data/block_factorys_bosses/worldgen/structure_set/sandworm_nest.json',
    'kubejs/data/block_factorys_bosses/worldgen/structure_set/yeti_hideout.json',
    'kubejs/data/block_factorys_bosses/tags/worldgen/biome/kraken_ship.json',
    'kubejs/data/block_factorys_bosses/tags/worldgen/biome/sandworm_nest.json',
    'kubejs/data/block_factorys_bosses/tags/worldgen/biome/yeti_hideout.json'
]:
    try:
        with open(path, 'r', encoding='utf-8') as f:
            print(f"=== {path} ===")
            print(f.read())
    except Exception as e:
        print(f"Error {path}: {e}")

