import zipfile
import glob

for jar in glob.glob('mods/*.jar'):
    with zipfile.ZipFile(jar) as z:
        for name in z.namelist():
            if 'stoneycore' in name and 'tags/' in name:
                print(f"{jar}: {name}")

