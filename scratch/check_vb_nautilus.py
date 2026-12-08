import zipfile

with zipfile.ZipFile('mods/VanillaBackport-neoforge-1.21.1-1.2.2.jar') as z:
    for n in z.namelist():
        if 'diamond_nautilus_armor' in n or 'nautilus_armor' in n:
            print(n)
            if n.endswith('.json'):
                print(z.read(n).decode('utf-8'))

