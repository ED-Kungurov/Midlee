import zipfile, json

with zipfile.ZipFile('mods/overgeared-neoforge-1.21.1-1.6.20.jar') as z:
    for n in z.namelist():
        if 'plate' in n and 'recipe' in n:
            print(n, z.read(n).decode('utf-8'))

