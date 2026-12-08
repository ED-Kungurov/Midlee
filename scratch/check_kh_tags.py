import zipfile

jar = 'mods/knightsheraldry-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if 'tags/' in name:
            print(name)
