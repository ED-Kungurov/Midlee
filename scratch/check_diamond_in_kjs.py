import os, re

with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

# Find REMOVED_ITEMS
m = re.search(r'const REMOVED_ITEMS = \[([\s\S]*?)\];', text)
if m:
    lines = m.group(1).splitlines()
    diamond_lines = [l.strip() for l in lines if 'diamond' in l or 'netherite' in l]
    print("Diamond / Netherite in REMOVED_ITEMS:")
    for l in diamond_lines:
        print("  ", l)

# Also check other files in kubejs/server_scripts
for f in os.listdir('kubejs/server_scripts'):
    p = os.path.join('kubejs/server_scripts', f)
    with open(p, 'r', encoding='utf-8') as fp:
        c = fp.read()
        for term in ['diamond_shovel', 'diamond_axe', 'diamond_hoe', 'diamond_sword', 'netherite_sword', 'diamond_spear']:
            if term in c:
                print(f"Term '{term}' found in {p}")

