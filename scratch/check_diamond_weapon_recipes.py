import os, zipfile, json

diamond_weapons = [
    'minecraft:diamond_sword',
    'minecraft:diamond_spear',
    'magistuarmory:diamond_stylet',
    'magistuarmory:diamond_shortsword',
    'magistuarmory:diamond_katzbalger',
    'magistuarmory:diamond_pike',
    'magistuarmory:diamond_ranseur',
    'magistuarmory:diamond_ahlspiess',
    'magistuarmory:diamond_chivalrylance',
    'magistuarmory:diamond_bastardsword',
    'magistuarmory:diamond_estoc',
    'magistuarmory:diamond_claymore',
    'magistuarmory:diamond_zweihander',
    'magistuarmory:diamond_flamebladedsword',
    'magistuarmory:diamond_lochaberaxe',
    'magistuarmory:diamond_concavehalberd',
    'magistuarmory:diamond_heavymace',
    'magistuarmory:diamond_heavywarhammer',
    'magistuarmory:diamond_lucernhammer',
    'magistuarmory:diamond_morgenstern',
    'magistuarmory:diamond_chainmorgenstern',
    'magistuarmory:diamond_guisarme'
]

print("=== CHECKING RECIPES IN JARS ===")
for jar in os.listdir('mods'):
    if jar.endswith('.jar'):
        try:
            with zipfile.ZipFile(os.path.join('mods', jar)) as z:
                for name in z.namelist():
                    if name.endswith('.json') and 'recipe' in name:
                        try:
                            data = json.loads(z.read(name).decode('utf-8'))
                            res = data.get('result', {})
                            res_id = res.get('id') if isinstance(res, dict) else res
                            if res_id in diamond_weapons or any(w in str(data) for w in diamond_weapons):
                                print(f"Recipe in {jar} -> {name}: result={res_id}, type={data.get('type')}")
                        except:
                            pass
        except:
            pass

print("\n=== CHECKING RECIPES IN KUBEJS ===")
for root, dirs, files in os.walk('kubejs'):
    for f in files:
        if f.endswith('.json') or f.endswith('.js'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                c = fp.read()
                for dw in diamond_weapons:
                    if dw in c:
                        print(f"Found {dw} in {p}")

