import zipfile

jar = r'c:\Users\1\AppData\Roaming\Hearth\meta\libraries\net\minecraft\client\1.21.1-20240808.144430\client-1.21.1-20240808.144430-extra.jar'
with zipfile.ZipFile(jar) as z:
    for name in [
        'data/minecraft/worldgen/configured_feature/ore_copper_large.json',
        'data/minecraft/worldgen/configured_feature/ore_copper_small.json'
    ]:
        print(f"=== {name} ===")
        print(z.read(name).decode('utf-8'))

