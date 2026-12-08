import json
import zipfile

jar = r'c:\Users\1\AppData\Roaming\Hearth\meta\libraries\net\minecraft\client\1.21.1-20240808.144430\client-1.21.1-20240808.144430-extra.jar'
with zipfile.ZipFile(jar) as z:
    for name in z.namelist():
        if name.startswith('data/minecraft/advancement/story/') and name.endswith('.json'):
            data = json.loads(z.read(name).decode('utf-8'))
            print(f"=== {name} ===")
            print(json.dumps(data, indent=2))

