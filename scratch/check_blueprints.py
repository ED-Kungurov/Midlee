import zipfile
import subprocess

jar = 'mods/stoneycore-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for name in z.namelist():
        if 'blueprint' in name.lower():
            print("blueprint file:", name)

# Also check knightsheraldry for blueprint or StructureSpawner
jar2 = 'mods/knightsheraldry-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar2) as z:
    for name in z.namelist():
        if 'blueprint' in name.lower() or 'spawner' in name.lower():
            print("KH file:", name)

