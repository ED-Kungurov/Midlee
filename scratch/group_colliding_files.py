with open('scratch/collisions_summary.txt', 'r', encoding='utf-8') as f:
    text = f.read()

import re
# Find all OEK files in collisions_summary
colliding_oek_files = set(re.findall(r'data/overgeared_epic_knights/recipe/[^\)\s]+', text))
print(f"Total colliding OEK recipe files: {len(colliding_oek_files)}")

# Group by category / blade type
by_type = {}
for fpath in sorted(colliding_oek_files):
    # e.g. data/overgeared_epic_knights/recipe/forging/pike_blade/copper_pike_blade.json
    parts = fpath.split('/')
    item_type = parts[-2]
    by_type.setdefault(item_type, []).append(fpath)

for itype, files in sorted(by_type.items()):
    print(f"\nType: {itype} ({len(files)} files)")
    for f in files:
        print(f"  - {f}")

