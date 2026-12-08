import json
import zipfile

jar = r'c:\Users\1\AppData\Roaming\Hearth\meta\libraries\net\minecraft\client\1.21.1-20240808.144430\client-1.21.1-20240808.144430-extra.jar'
with zipfile.ZipFile(jar) as z:
    for name in [
        'data/minecraft/advancement/adventure/adventuring_time.json',
        'data/minecraft/advancement/adventure/kill_all_mobs.json',
        'data/minecraft/advancement/nether/explore_nether.json',
        'data/minecraft/advancement/adventure/walk_on_powder_snow_with_leather_boots.json'
    ]:
        data = json.loads(z.read(name).decode('utf-8'))
        print(f"=== {name} ===")
        print(json.dumps(data, indent=2)[:500])

