import re

with open('scratch/overworld_tag.txt', 'r', encoding='utf-8') as f:
    text = f.read()

biomes = re.findall(r'biome:"([^"]+)"', text)
print('Total biome entries:', len(biomes))
print('Vanilla biomes:', len([b for b in biomes if b.startswith('minecraft:')]))
print('Woodlands biomes:', len([b for b in biomes if b.startswith('woodlands:')]))
other = [b for b in biomes if not b.startswith('minecraft:') and not b.startswith('woodlands:')]
print('Other biomes:', len(other), set(other))
