import zipfile

with zipfile.ZipFile('mods/knightsheraldry-neoforge-1.21.1-1.2.0.jar') as z:
    for n in sorted(z.namelist()):
        if not n.endswith('.png') and not n.endswith('.ogg') and not n.endswith('.obj') and not n.endswith('.json'):
            print(n)

