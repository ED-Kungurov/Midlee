import os
import json
import re

# 1. Update main.js for Knights & Heraldry
print("=== Updating main.js ===")
main_path = 'kubejs/server_scripts/main.js'
with open(main_path, 'r', encoding='utf-8') as f:
    main_content = f.read()

# Replace need_quenching: true with need_quenching: false
# First check how many
count_nq_true = main_content.count('need_quenching: true')
print(f"need_quenching: true count before: {count_nq_true}")

updated_main = main_content.replace('need_quenching: true', 'need_quenching: false')
print(f"need_quenching: true count after: {updated_main.count('need_quenching: true')}")
print(f"need_quenching: false count after: {updated_main.count('need_quenching: false')}")

# Add event listener if not already present
kh_listener = """
// Fix: Remove 'overgeared:heated' component from Knights & Heraldry armor
ItemEvents.crafted(event => {
    let item = event.item;
    if (item && item.id && item.id.startsWith('knightsheraldry:')) {
        try {
            let ModComponents = Java.loadClass('net.stirdrem.overgeared.components.ModComponents');
            let heatedType = ModComponents.HEATED_COMPONENT.get();
            item.remove(heatedType);
        } catch (e) {}
    }
});

PlayerEvents.inventoryChanged(event => {
    let item = event.item;
    if (item && item.id && item.id.startsWith('knightsheraldry:')) {
        try {
            let ModComponents = Java.loadClass('net.stirdrem.overgeared.components.ModComponents');
            let heatedType = ModComponents.HEATED_COMPONENT.get();
            if (item.has(heatedType)) {
                item.remove(heatedType);
            }
        } catch (e) {}
    }
});
"""

if 'Fix: Remove \'overgeared:heated\' component from Knights & Heraldry armor' not in updated_main:
    updated_main += "\n" + kh_listener

with open(main_path, 'w', encoding='utf-8') as f:
    f.write(updated_main)
print("main.js updated successfully.")

# 2. Update the 30 colliding OEK recipe files
print("\n=== Updating 30 colliding OEK recipe files ===")
with open('scratch/test_candidates.py', 'r', encoding='utf-8') as f:
    code = f.read()
exec(compile(code, 'test_candidates.py', 'exec'))

for rel_path, (pat, key, res_id) in proposals.items():
    kjs_rel = rel_path.replace('data/overgeared_epic_knights/recipe/', '')
    full_path = os.path.join('kubejs/data/overgeared_epic_knights/recipe', kjs_rel)
    
    if os.path.exists(full_path):
        with open(full_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    else:
        # Create directory if needed
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        data = {
            "type": "overgeared:forging",
            "hammering": 4,
            "needs_minigame": True,
            "show_notification": True
        }
    
    # Update fields
    data['pattern'] = pat
    data['key'] = key
    data['result'] = {'count': 1, 'id': res_id}
    data['requires_blueprint'] = False
    
    with open(full_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
    print(f"Updated: {kjs_rel}")

# 3. For all other active recipes in kubejs/data/overgeared_epic_knights/recipe/, set requires_blueprint = False
print("\n=== Setting requires_blueprint: false on active recipes ===")
kjs_base = 'kubejs/data/overgeared_epic_knights/recipe'
modified_bp_count = 0
for root, dirs, files in os.walk(kjs_base):
    for f in files:
        if f.endswith('.json'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8') as fp:
                try:
                    d = json.load(fp)
                except:
                    continue
            if d.get('type') == 'overgeared:forging':
                res = d.get('result', {})
                res_id = res.get('id') if isinstance(res, dict) else res
                if res_id not in removed_items:
                    if d.get('requires_blueprint') is True:
                        d['requires_blueprint'] = False
                        with open(p, 'w', encoding='utf-8') as fp:
                            json.dump(d, fp, indent=2)
                        modified_bp_count += 1

print(f"Set requires_blueprint: false on {modified_bp_count} active recipes.")

