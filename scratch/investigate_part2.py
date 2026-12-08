import os, zipfile

print("=== 2. DIAMOND NAUTILUS ARMOR ===")
for root, dirs, files in os.walk('.'):
    if 'node_modules' in root or '.git' in root:
        continue
    for f in files:
        if f.endswith('.json') or f.endswith('.js') or f.endswith('.toml'):
            p = os.path.join(root, f)
            try:
                with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                    content = fp.read()
                    if 'nautilus' in content:
                        print("Found in file:", p)
            except:
                pass

for jar in os.listdir('mods'):
    if jar.endswith('.jar'):
        try:
            with zipfile.ZipFile(os.path.join('mods', jar)) as z:
                for name in z.namelist():
                    if 'nautilus' in name:
                        print(f"Found in jar {jar}: {name}")
        except:
            pass

