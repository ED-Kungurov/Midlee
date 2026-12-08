import os, zipfile, json, re

print("=== 1. STEEL CORE MODIFIER ===")
for root, dirs, files in os.walk('.'):
    if 'node_modules' in root or '.git' in root:
        continue
    for f in files:
        if f.endswith('.json') or f.endswith('.js'):
            p = os.path.join(root, f)
            try:
                with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                    content = fp.read()
                    if 'steel_core_modifier' in content:
                        print("Found in file:", p)
            except:
                pass

# Check in jars
for jar in os.listdir('mods'):
    if jar.endswith('.jar'):
        try:
            with zipfile.ZipFile(os.path.join('mods', jar)) as z:
                for name in z.namelist():
                    if 'steel_core_modifier' in name:
                        print(f"Found in jar {jar}: {name}")
                        if name.endswith('.json'):
                            print(z.read(name).decode('utf-8'))
        except:
            pass

