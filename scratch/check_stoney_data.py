import zipfile

jar = 'mods/stoneycore-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if name.startswith('data/'):
            print(name)

