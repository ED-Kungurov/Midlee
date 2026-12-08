import zipfile
import glob

for jar in glob.glob('mods/*.jar'):
    with zipfile.ZipFile(jar) as z:
        for name in z.namelist():
            if name.endswith('.class'):
                content = z.read(name)
                if b'StructureSpawnRegistry' in content:
                    print(f"StructureSpawnRegistry in {jar}: {name}")
                if b'craftmans_forge' in content:
                    print(f"craftmans_forge in {jar}: {name}")

