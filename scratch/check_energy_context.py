import os

print("=== SEARCHING CONFIGS ===")
for root, dirs, files in os.walk('config'):
    for f in files:
        p = os.path.join(root, f)
        try:
            with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                c = fp.read()
                if 'knightsheraldry' in c:
                    print(f"Config references KH: {p}")
                if 'stamina' in c.lower() or 'energy' in c.lower():
                    # check if related to armor or KH
                    if 'knights' in c.lower() or 'armor' in c.lower() or 'drain' in c.lower():
                        print(f"Config with stamina/energy & armor: {p}")
        except:
            pass

print("\n=== SEARCHING MODS LIST ===")
for m in sorted(os.listdir('mods')):
    print(m)

