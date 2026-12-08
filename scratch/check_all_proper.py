import re, zipfile, glob

mod_jars = {
    'block_factorys_bosses': glob.glob('mods/*block_factorys_bosses*.jar')[0],
    'compatdelight': glob.glob('mods/*compatdelight*.jar')[0],
    'mowziesmobs': glob.glob('mods/*mowzie*.jar')[0],
    'irons_artifice': glob.glob('mods/*irons_artifice*.jar')[0],
    'magistuarmory': glob.glob('mods/*epic-knights*.jar')[0],
    'stoneycore': glob.glob('mods/*stoneycore*.jar')[0]
}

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

invalid = []
for it in items:
    modid, name = it.split(':')
    if modid == 'minecraft':
        continue
    jar = mod_jars.get(modid)
    if not jar:
        continue
    with zipfile.ZipFile(jar, 'r') as z:
        names = z.namelist()
        m1 = f'assets/{modid}/models/item/{name}.json'
        m2 = f'assets/{modid}/models/block/{name}.json'
        m3 = f'assets/{modid}/items/{name}.json'
        if m1 not in names and m2 not in names and m3 not in names:
            invalid.append(it)

print(f'Invalid items ({len(invalid)}):', invalid)
