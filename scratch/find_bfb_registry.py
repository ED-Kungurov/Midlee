import zipfile, subprocess

jar_path = 'mods/block_factorys_bosses-2.1.2-neo-1.21.1.jar'
with zipfile.ZipFile(jar_path, 'r') as z:
    for f in z.namelist():
        if f.endswith('.class') and ('item' in f.lower() or 'registry' in f.lower() or 'block' in f.lower()):
            data = z.read(f)
            if b'dead_yeti' in data:
                print('Found dead_yeti in class:', f)
            if b'kraken_cannon' in data:
                print('Found kraken_cannon in class:', f)
