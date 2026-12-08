import zipfile, glob, re

jars = glob.glob('mods/*entity_model_features*.jar')
with zipfile.ZipFile(jars[0]) as z:
    for name in z.namelist():
        if 'Variable' in name and name.endswith('.class'):
            content = z.read(name).decode('latin1', errors='ignore')
            for s in re.findall(r'[a-zA-Z0-9_]{3,}', content):
                if any(k in s.lower() for k in ['first_person', 'is_in_gui', 'hand', 'is_gui', 'in_gui']):
                    print(name, s)
