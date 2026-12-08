import subprocess, zipfile, os

jar_path = 'mods/compatdelight-1.0.1.1.jar'
with zipfile.ZipFile(jar_path, 'r') as z:
    for f in z.namelist():
        if 'naturalistdelight' in f or 'mowziesdelight' in f:
            if f.endswith('.class'):
                z.extract(f, 'scratch')

for cls_path in [
    'scratch/net/fixerlink/compatdelight/compat/naturalistdelight/item/NaturalistModItems.class',
    'scratch/net/fixerlink/compatdelight/compat/mowziesdelight/item/MowziesMobsModItems.class'
]:
    print('=== ' + cls_path + ' ===')
    res = subprocess.run(['javap', '-p', cls_path], capture_output=True, text=True)
    print(res.stdout)
