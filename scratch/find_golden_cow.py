import zipfile
import glob
import os

for jar in glob.glob('mods/*.jar'):
    with zipfile.ZipFile(jar) as z:
        for name in z.namelist():
            if 'apple' in name.lower() and 'cow' in name.lower():
                print(f"{jar}: {name}")
            elif 'golden_cow' in name.lower() or 'golden_apple_cow' in name.lower():
                print(f"{jar}: {name}")

