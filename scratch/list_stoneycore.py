import zipfile

with zipfile.ZipFile('mods/stoneycore-neoforge-1.21.1-1.2.0.jar') as z:
    for n in sorted(z.namelist()):
        if n.endswith('.class'):
            print(n)

