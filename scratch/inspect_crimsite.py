import zipfile
import json

jar = 'mods/create-1.21.1-6.0.10.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if 'crimsite' in name:
            print(f"CREATE: {name}")
            if name.endswith('.json'):
                print(z.read(name).decode('utf-8'))

