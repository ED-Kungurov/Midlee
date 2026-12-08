import zipfile

jar_path = 'mods/block_factorys_bosses-2.1.2-neo-1.21.1.jar'
with zipfile.ZipFile(jar_path, 'r') as z:
    for f in z.namelist():
        if 'dead_yeti' in f:
            print('dead_yeti file:', f)
        if 'kraken_cannon' in f:
            print('kraken_cannon file:', f)
