import zipfile
import glob

for jar in glob.glob('mods/*.jar'):
    with zipfile.ZipFile(jar) as z:
        for name in z.namelist():
            if 'banduty' in name or 'stoney' in name:
                print(f"{jar}: {name}")
                break

