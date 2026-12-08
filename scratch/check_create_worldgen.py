import zipfile

jar = 'mods/create-1.21.1-6.0.10.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if 'worldgen' in name:
            print(name)

