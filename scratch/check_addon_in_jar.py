import zipfile

with zipfile.ZipFile('mods/overgeared_epic_knights-1.21.1-1.1.1.jar') as z:
    for n in z.namelist():
        if 'addon' in n or 'dagger_blade' in n or 'goedendag' in n or 'rondel' in n:
            print("From JAR:", n)

