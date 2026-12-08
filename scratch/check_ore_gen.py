import os
import json

files = [
    'kubejs/data/kubejs/neoforge/biome_modifier/remove_ores.json',
    'kubejs/data/minecraft/worldgen/configured_feature/ore_copper_large.json',
    'kubejs/data/minecraft/worldgen/configured_feature/ore_copper_small.json',
    'kubejs/data/minecraft/worldgen/configured_feature/ore_gold.json',
    'kubejs/data/minecraft/worldgen/configured_feature/ore_gold_buried.json',
    'kubejs/data/minecraft/worldgen/configured_feature/ore_iron.json',
    'kubejs/data/minecraft/worldgen/configured_feature/ore_iron_small.json'
]

for f in files:
    if os.path.exists(f):
        print(f"=== {f} ===")
        with open(f, 'r', encoding='utf-8') as fl:
            print(fl.read())

