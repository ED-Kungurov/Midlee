import os, zipfile, subprocess

jar_path = None
for f in os.listdir('mods'):
    if 'knights' in f.lower() or 'heraldry' in f.lower():
        print("Found jar:", f)
        jar_path = os.path.join('mods', f)

if jar_path:
    with zipfile.ZipFile(jar_path) as z:
        for name in z.namelist():
            if 'config' in name or 'energy' in name.lower() or 'stamina' in name.lower() or 'mana' in name.lower():
                print("  ", name)

