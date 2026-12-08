import json

files = [
    'kubejs/data/apple_cows/neoforge/biome_modifier/golden_apple_cow_spawns.json',
    'kubejs/data/kubejs/worldgen/configured_feature/crimsite_ore.json',
    'kubejs/data/kubejs/worldgen/placed_feature/crimsite_ore.json',
    'kubejs/data/kubejs/neoforge/biome_modifier/add_crimsite_ore.json',
    'kubejs/data/minecraft/worldgen/configured_feature/ore_copper_large.json',
    'kubejs/data/minecraft/worldgen/configured_feature/ore_copper_small.json',
    'kubejs/data/mca/recipe/civil_registry.json',
    'kubejs/data/mca/recipe/villager_tracker.json',
    'kubejs/data/mca/gifts/rich_blocks.json',
    'kubejs/data/mca/gifts/rich_ores.json'
]

for f in files:
    with open(f, 'r', encoding='utf-8') as fl:
        try:
            data = json.load(fl)
            print(f"OK: {f}")
        except Exception as e:
            print(f"FAIL: {f} -> {e}")

