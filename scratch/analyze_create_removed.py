import re
import json

with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

m = re.search(r'const REMOVED_ITEMS\s*=\s*\[(.*?)\];', text, re.DOTALL)
if m:
    items = re.findall(r'[\'\"]([^\'\"]+)[\'\"]', m.group(1))
    create_removed = sorted([i for i in items if i.startswith('create:')])
    print(f'Total create removed items in REMOVED_ITEMS: {len(create_removed)}')
    for item in create_removed:
        print(' ', item)

