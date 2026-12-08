import re, zipfile, glob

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

# Check block_factorys_bosses items
bfb_jar = glob.glob('mods/*block_factorys_bosses*.jar')[0]
bfb_valid = set()
with zipfile.ZipFile(bfb_jar, 'r') as z:
    for f in z.namelist():
        if f.startswith('assets/block_factorys_bosses/models/item/'):
            bfb_valid.add('block_factorys_bosses:' + f.replace('assets/block_factorys_bosses/models/item/', '').replace('.json', ''))

# Also check from class file
import subprocess
z = zipfile.ZipFile(bfb_jar, 'r')
z.extract('net/unusual/block_factorys_bosses/init/BossesRiseItems.class', 'scratch')
res = subprocess.run(['javap', '-p', 'scratch/net/unusual/block_factorys_bosses/init/BossesRiseItems.class'], capture_output=True, text=True)
bfb_registered = set()
for line in res.stdout.splitlines():
    mat = re.search(r'DeferredItem<[^>]+>\s+([A-Z0-9_]+);', line)
    if mat:
        bfb_registered.add('block_factorys_bosses:' + mat.group(1).lower())

print('Items in REMOVED_ITEMS from block_factorys_bosses not registered:')
for it in items:
    if it.startswith('block_factorys_bosses:'):
        if it not in bfb_registered:
            print(f'INVALID BFB: {it}')
