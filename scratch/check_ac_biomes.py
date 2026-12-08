import zipfile

jar = 'mods/apple_cows-1.0.1+1.21.1-neoforge.jar'
with zipfile.ZipFile(jar) as z:
    for name in z.namelist():
        if 'biome' in name and name.endswith('.json'):
            print(f"=== {name} ===")
            print(z.read(name).decode('utf-8'))

