import zipfile

jar = 'mods/knightsheraldry-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for name in z.namelist():
        if name.endswith('.class'):
            content = z.read(name)
            if b'BlueprintItem' in content or b'StructureSpawner' in content:
                print(name)

