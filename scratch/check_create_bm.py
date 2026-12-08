import zipfile

jar = 'mods/create-1.21.1-6.0.10.jar'
with zipfile.ZipFile(jar) as z:
    for name in z.namelist():
        if 'biome_modifier' in name:
            print(f"=== {name} ===")
            print(z.read(name).decode('utf-8'))

