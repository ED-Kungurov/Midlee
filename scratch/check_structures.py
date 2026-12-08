import zipfile
import glob

mods_to_check = ['stoneycore', 'knightsheraldry']

for jar in glob.glob('mods/*.jar'):
    for mod in mods_to_check:
        if mod in jar.lower():
            print(f"\n================ JAR: {jar} ================")
            with zipfile.ZipFile(jar) as z:
                for name in sorted(z.namelist()):
                    if 'worldgen' in name or 'structure' in name:
                        print(name)

