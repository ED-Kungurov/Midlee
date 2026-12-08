import os, zipfile, json

jars = [
    'mods/overgeared-neoforge-1.21.1-1.6.20.jar',
    'mods/epic-knights-1.21.1-neoforge-10.17.jar',
    'mods/VanillaBackport-neoforge-1.21.1-1.2.2.jar',
    'mods/overgeared_epic_knights-1.21.1-1.1.1.jar'
]

for jar in jars:
    with zipfile.ZipFile(jar) as z:
        for n in z.namelist():
            if 'recipe' in n and n.endswith('.json'):
                try:
                    data = json.loads(z.read(n).decode('utf-8'))
                    res = data.get('result', {})
                    res_id = res.get('id') if isinstance(res, dict) else res
                    if not res_id:
                        res_id = data.get('result', {}).get('item')
                    # check if diamond weapon
                    if res_id and ('diamond' in res_id):
                        if any(w in res_id for w in ['sword', 'spear', 'blade', 'dagger', 'mace', 'axe', 'lance', 'pike', 'estoc', 'claymore', 'hammer', 'halberd']):
                            print(f"{jar} -> {n}: type={data.get('type')}, result={res_id}")
                except Exception as e:
                    pass

