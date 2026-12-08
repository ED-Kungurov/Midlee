import re, zipfile, glob, os

with open('kubejs/startup_scripts/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

m = re.search(r'const REMOVED_ITEMS\s*=\s*\[(.*?)\];', text, re.DOTALL)
items = []
for line in m.group(1).splitlines():
    line = line.strip()
    if line.startswith('//') or not line:
        continue
    it = re.search(r"'([^']+)'", line)
    if it:
        items.append(it.group(1))

print(f'Checking {len(items)} items in REMOVED_ITEMS...')

# Map modid -> jar
mod_jars = {}
for jar in glob.glob('mods/*.jar'):
    try:
        with zipfile.ZipFile(jar, 'r') as z:
            for n in ['META-INF/neoforge.mods.toml', 'META-INF/mods.toml']:
                if n in z.namelist():
                    content = z.read(n).decode('utf-8', 'ignore')
                    for line in content.splitlines():
                        line = line.strip()
                        if line.startswith('modId='):
                            modid = line.split('=')[1].strip().strip('"').strip("'")
                            mod_jars[modid] = jar
    except:
        pass

# Vanilla items
vanilla_items = {
    'minecraft:wooden_sword', 'minecraft:wooden_shovel', 'minecraft:wooden_pickaxe',
    'minecraft:wooden_axe', 'minecraft:wooden_hoe', 'minecraft:stone_sword',
    'minecraft:stone_shovel', 'minecraft:stone_pickaxe', 'minecraft:stone_axe',
    'minecraft:stone_hoe', 'minecraft:iron_sword', 'minecraft:iron_shovel',
    'minecraft:iron_pickaxe', 'minecraft:iron_axe', 'minecraft:iron_hoe',
    'minecraft:golden_sword', 'minecraft:golden_shovel', 'minecraft:golden_pickaxe',
    'minecraft:golden_axe', 'minecraft:golden_hoe', 'minecraft:diamond_sword',
    'minecraft:diamond_shovel', 'minecraft:diamond_pickaxe', 'minecraft:diamond_axe',
    'minecraft:diamond_hoe', 'minecraft:netherite_sword', 'minecraft:netherite_shovel',
    'minecraft:netherite_pickaxe', 'minecraft:netherite_axe', 'minecraft:netherite_hoe',
    'minecraft:copper_sword', 'minecraft:copper_shovel', 'minecraft:copper_pickaxe',
    'minecraft:copper_axe', 'minecraft:copper_hoe', 'minecraft:copper_helmet',
    'minecraft:copper_chestplate', 'minecraft:copper_leggings', 'minecraft:copper_boots',
    'minecraft:chainmail_helmet', 'minecraft:chainmail_chestplate', 'minecraft:chainmail_leggings',
    'minecraft:chainmail_boots', 'minecraft:iron_helmet', 'minecraft:iron_chestplate',
    'minecraft:iron_leggings', 'minecraft:iron_boots', 'minecraft:diamond_helmet',
    'minecraft:diamond_chestplate', 'minecraft:diamond_leggings', 'minecraft:diamond_boots',
    'minecraft:netherite_helmet', 'minecraft:netherite_chestplate', 'minecraft:netherite_leggings',
    'minecraft:netherite_boots', 'minecraft:shield', 'minecraft:diamond_horse_armor',
    'minecraft:leather_helmet', 'minecraft:leather_chestplate', 'minecraft:leather_leggings', 'minecraft:leather_boots'
}

invalid_items = []
for it in items:
    modid, name = it.split(':')
    if modid == 'minecraft':
        continue
    jar = mod_jars.get(modid)
    if not jar:
        invalid_items.append((it, f'Mod {modid} not found'))
        continue
    with zipfile.ZipFile(jar, 'r') as z:
        m1 = f'assets/{modid}/models/item/{name}.json'
        m2 = f'assets/{modid}/models/block/{name}.json'
        m3 = f'assets/{modid}/items/{name}.json'
        names = z.namelist()
        if m1 not in names and m2 not in names and m3 not in names:
            invalid_items.append((it, f'Model not found in {jar}'))

print(f'Total invalid items: {len(invalid_items)}')
for it, reason in invalid_items:
    print(f'  {it}: {reason}')
