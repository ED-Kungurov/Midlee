import zipfile

jar = 'mods/block_factorys_bosses-2.1.2-neo-1.21.1.jar'
with zipfile.ZipFile(jar) as z:
    for name in z.namelist():
        if 'bf_boss' in name:
            print(name)
            print(z.read(name).decode('utf-8'))

