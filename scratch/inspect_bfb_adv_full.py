import json
import zipfile

jar = 'mods/block_factorys_bosses-2.1.2-neo-1.21.1.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if name.startswith('data/block_factorys_bosses/advancement/') and name.endswith('.json'):
            adv_id = name.replace('data/block_factorys_bosses/advancement/', 'block_factorys_bosses:').replace('.json', '')
            data = json.loads(z.read(name).decode('utf-8'))
            if 'display' in data:
                print(f"=== {adv_id} ===")
                print(json.dumps(data, indent=2))

