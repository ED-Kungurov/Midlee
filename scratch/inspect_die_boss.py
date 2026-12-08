import json
import zipfile

jar = 'mods/block_factorys_bosses-2.1.2-neo-1.21.1.jar'
with zipfile.ZipFile(jar) as z:
    data = json.loads(z.read('data/block_factorys_bosses/advancement/die_boss.json').decode('utf-8'))
    print(json.dumps(data, indent=2))

