import os
import glob
import zipfile

for jar in glob.glob('mods/*.jar'):
    name = os.path.basename(jar).lower()
    if 'stone' in name:
        print("Mod with 'stone':", jar)
    with zipfile.ZipFile(jar) as z:
        structures = [f for f in z.namelist() if 'worldgen/structure_set' in f]
        if structures:
            print(f"{os.path.basename(jar)} has structure sets: {len(structures)}")
            for s in structures[:5]:
                print("   ", s)

