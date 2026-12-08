import json
import zipfile

jar = 'mods/mowziesmobs-1.21.1-1.8.2.jar'
with zipfile.ZipFile(jar) as z:
    for name in ['root.json', 'kill_ferrous_wroughtnaut.json', 'kill_frostmaw.json', 'sculptor_challenge.json', 'steal_ice_crystal.json', 'suns_blessing.json', 'sculptor_failure.json']:
        data = json.loads(z.read(f'data/mowziesmobs/advancement/{name}').decode('utf-8'))
        print(f"=== {name} ===")
        print(json.dumps(data, indent=2))

