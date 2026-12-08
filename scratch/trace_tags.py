import json, os, glob, zipfile

tags = {}

def add_tag_file(tag_key, data):
    replace = data.get('replace', False)
    vals = data.get('values', [])
    clean_vals = []
    for v in vals:
        if isinstance(v, dict): clean_vals.append(v['id'])
        else: clean_vals.append(v)
    if tag_key not in tags or replace:
        tags[tag_key] = list(clean_vals)
    else:
        tags[tag_key].extend(clean_vals)

# 1. Vanilla
with zipfile.ZipFile('c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-extra.jar') as z:
    for n in z.namelist():
        if n.startswith('data/') and '/tags/block/' in n and n.endswith('.json'):
            parts = n.split('/')
            ns = parts[1]
            tag_name = '/'.join(parts[4:])[:-5]
            add_tag_file(f'{ns}:{tag_name}', json.loads(z.read(n)))

# 2. Mods
for jar in glob.glob('mods/*.jar'):
    try:
        with zipfile.ZipFile(jar) as z:
            for n in z.namelist():
                if n.startswith('data/') and '/tags/block/' in n and n.endswith('.json'):
                    parts = n.split('/')
                    ns = parts[1]
                    tag_name = '/'.join(parts[4:])[:-5]
                    add_tag_file(f'{ns}:{tag_name}', json.loads(z.read(n)))
    except: pass

# 3. KubeJS datapack (overrides)
for root, dirs, files in os.walk('kubejs/data'):
    for f in files:
        if f.endswith('.json') and 'tags/block' in root.replace('\\', '/'):
            parts = root.replace('\\', '/').split('/')
            idx = parts.index('tags')
            ns = parts[idx-1]
            sub = '/'.join(parts[idx+2:])
            tag_name = (sub + '/' + f[:-5]) if sub else f[:-5]
            add_tag_file(f'{ns}:{tag_name}', json.load(open(os.path.join(root, f), 'r', encoding='utf-8')))

def resolve(tag_key, visited=None):
    if visited is None: visited = set()
    if tag_key in visited: return set()
    visited.add(tag_key)
    res = set()
    for v in tags.get(tag_key, []):
        if v.startswith('#'):
            res.update(resolve(v[1:], visited))
        else:
            res.add(v)
    return res

if __name__ == '__main__':
    copper_incorrect = resolve('overgeared:incorrect_for_copper_tool')
    stone_incorrect = resolve('minecraft:incorrect_for_stone_tool')
    iron_incorrect = resolve('minecraft:incorrect_for_iron_tool')

    print('=== RESOLVED INCORRECT_FOR_COPPER_TOOL ===')
    print('Total items in incorrect_for_copper_tool:', len(copper_incorrect))
    print('Zinc ore in incorrect_for_copper_tool?', 'create:zinc_ore' in copper_incorrect)
    print('Deepslate zinc ore in incorrect_for_copper_tool?', 'create:deepslate_zinc_ore' in copper_incorrect)
    print('Raw zinc block in incorrect_for_copper_tool?', 'create:raw_zinc_block' in copper_incorrect)
    print('Iron ore in incorrect_for_copper_tool?', 'minecraft:iron_ore' in copper_incorrect)
    print('Diamond ore in incorrect_for_copper_tool? (must be True)', 'minecraft:diamond_ore' in copper_incorrect)
    print('Gold ore in incorrect_for_copper_tool? (must be True)', 'minecraft:gold_ore' in copper_incorrect)

    print('=== STONE TOOL ===')
    print('Zinc ore in incorrect_for_stone_tool? (must be True)', 'create:zinc_ore' in stone_incorrect)
    print('Iron ore in incorrect_for_stone_tool? (must be True)', 'minecraft:iron_ore' in stone_incorrect)

    print('=== CAN COPPER TOOL MINE ZINC? ===')
    print('CAN MINE ZINC ORE:', 'create:zinc_ore' not in copper_incorrect)
    print('CAN MINE DEEPSLATE ZINC ORE:', 'create:deepslate_zinc_ore' not in copper_incorrect)
    print('CAN MINE IRON ORE:', 'minecraft:iron_ore' not in copper_incorrect)
