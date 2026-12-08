import glob
import zipfile

for jar in glob.glob('mods/*.jar'):
    with zipfile.ZipFile(jar) as z:
        for name in z.namelist():
            if 'stoneycore' in name and ('structure' in name or 'worldgen' in name):
                print(f"{jar}: {name}")

