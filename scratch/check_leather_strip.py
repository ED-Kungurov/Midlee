import os, zipfile, json

for jar in os.listdir('mods'):
    if jar.endswith('.jar'):
        try:
            with zipfile.ZipFile(os.path.join('mods', jar)) as z:
                for n in z.namelist():
                    if 'leather_strip' in n and 'recipe' in n:
                        print(f"Jar {jar}: {n}")
                        print(z.read(n).decode('utf-8'))
        except:
            pass

for root, dirs, files in os.walk('kubejs'):
    for f in files:
        if f.endswith('.json') or f.endswith('.js'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                c = fp.read()
                if 'leather_strip' in c:
                    print(f"KubeJS {p}")

