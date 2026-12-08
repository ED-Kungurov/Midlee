import json
import zipfile

with open("kubejs/server_scripts/main.js", "r", encoding="utf-8") as f:
    lines = f.readlines()

removed_items = set()
for line in lines[3:875]:
    line = line.strip()
    if line.startswith("//"):
        continue
    if "'" in line:
        parts = line.split("'")
        if len(parts) >= 2:
            removed_items.add(parts[1])

jar_path = 'mods/create-1.21.1-6.0.10.jar'
advancements = {}

with zipfile.ZipFile(jar_path) as z:
    for name in z.namelist():
        if name.startswith('data/create/advancement/') and name.endswith('.json'):
            adv_id = name.replace('data/create/advancement/', 'create:').replace('.json', '')
            data = json.loads(z.read(name).decode('utf-8'))
            advancements[adv_id] = data

display_advs = {k: v for k, v in advancements.items() if 'display' in v}

print(f"Total display advancements in Create: {len(display_advs)}")

# Find root(s)
roots = [k for k, v in display_advs.items() if 'parent' not in v]
print(f"Roots: {roots}")

# Build child graph
children = {k: [] for k in display_advs}
for k, v in display_advs.items():
    p = v.get('parent')
    if p in children:
        children[p].append(k)

def check_self_impossible(adv_id):
    data = display_advs[adv_id]
    icon = data.get('display', {}).get('icon', {}).get('id', '')
    if icon in removed_items:
        return True, f"icon {icon} removed"
    raw = json.dumps(data.get('criteria', {}))
    for r in removed_items:
        if r in raw:
            return True, f"criteria contains {r}"
    return False, ""

status = {}
for k in display_advs:
    imp, reason = check_self_impossible(k)
    status[k] = {'self_impossible': imp, 'reason': reason}

# Now propagate impossibility downwards
def propagate():
    changed = False
    for k, v in display_advs.items():
        p = v.get('parent')
        if p and p in status:
            if status[p].get('impossible', False) and not status[k].get('impossible', False):
                status[k]['impossible'] = True
                status[k]['reason'] = f"parent {p} is impossible"
                changed = True
        if status[k]['self_impossible'] and not status[k].get('impossible', False):
            status[k]['impossible'] = True
            changed = True
    if changed:
        propagate()

propagate()

possible = [k for k, v in status.items() if not v.get('impossible', False)]
impossible = [k for k, v in status.items() if v.get('impossible', False)]

print(f"\nPossible display advancements: {len(possible)}")
print(f"Impossible display advancements: {len(impossible)}")

print("\n--- POSSIBLE ADVANCEMENTS ---")
for k in sorted(possible):
    print(f"  {k} (parent: {display_advs[k].get('parent')})")

print("\n--- IMPOSSIBLE ADVANCEMENTS (and reasons) ---")
for k in sorted(impossible):
    print(f"  {k}: {status[k]['reason']}")

