import os

kjs_dir = 'kubejs/data/overgeared_epic_knights/recipe'
categories = {}
for root, dirs, files in os.walk(kjs_dir):
    rel = os.path.relpath(root, kjs_dir).replace('\\', '/')
    if files:
        categories[rel] = len([f for f in files if f.endswith('.json')])

for cat, count in sorted(categories.items()):
    print(f'{cat}: {count} files')

