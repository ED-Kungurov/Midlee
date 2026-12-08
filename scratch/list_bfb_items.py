import subprocess, zipfile, re

jar_path = 'mods/block_factorys_bosses-2.1.2-neo-1.21.1.jar'
with zipfile.ZipFile(jar_path, 'r') as z:
    z.extract('net/unusual/block_factorys_bosses/init/BossesRiseItems.class', 'scratch')

res = subprocess.run(['javap', '-p', 'scratch/net/unusual/block_factorys_bosses/init/BossesRiseItems.class'], capture_output=True, text=True)
items = []
for line in res.stdout.splitlines():
    m = re.search(r'DeferredItem<[^>]+>\s+([A-Z0-9_]+);', line)
    if m:
        items.append(m.group(1).lower())
print(f'Total items in BossesRiseItems: {len(items)}')
print(items)
