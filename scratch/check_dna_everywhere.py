import os, zipfile

for jar in os.listdir('mods'):
    if jar.endswith('.jar'):
        try:
            with zipfile.ZipFile(os.path.join('mods', jar)) as z:
                for name in z.namelist():
                    if name.endswith('.json') and ('loot_table' in name or 'recipe' in name or 'tags' in name):
                        try:
                            content = z.read(name).decode('utf-8')
                            if 'diamond_nautilus_armor' in content:
                                print(f"Found in {jar} -> {name}")
                        except:
                            pass
        except:
            pass

