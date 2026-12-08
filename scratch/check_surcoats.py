import os, zipfile, json

surcoats = [
    'knightsheraldry:surcoat',
    'knightsheraldry:surcoat_sleeveless',
    'knightsheraldry:civilian_surcoat',
    'knightsheraldry:giornea'
]

print("=== CHECKING KH JAR FOR SURCOATS ===")
with zipfile.ZipFile('mods/knightsheraldry-neoforge-1.21.1-1.2.0.jar') as z:
    for n in z.namelist():
        if 'recipe' in n and n.endswith('.json'):
            try:
                d = json.loads(z.read(n).decode('utf-8'))
                s = json.dumps(d)
                for sc in surcoats:
                    sc_name = sc.split(':')[-1]
                    if sc_name in n or sc in s:
                        print(f"Recipe {n}:")
                        print(" ", json.dumps(d, indent=2))
            except:
                pass

print("\n=== CHECKING KUBEJS FOR SURCOATS ===")
for root, dirs, files in os.walk('kubejs'):
    for f in files:
        if f.endswith('.json') or f.endswith('.js'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                c = fp.read()
                for sc in surcoats:
                    if sc in c:
                        print(f"Found {sc} in {p}")

