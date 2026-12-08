import os, zipfile, json

recipes_found = []
for jar in os.listdir('mods'):
    if jar.endswith('.jar'):
        try:
            with zipfile.ZipFile(os.path.join('mods', jar)) as z:
                for n in z.namelist():
                    if 'recipe' in n and n.endswith('.json'):
                        try:
                            d = json.loads(z.read(n).decode('utf-8'))
                            s = json.dumps(d)
                            # check if diamond weapon
                            if any(w in s for w in [
                                'diamond_sword', 'diamond_spear', 'diamond_bastardsword',
                                'diamond_chivalrylance', 'diamond_claymore', 'diamond_concavehalberd',
                                'diamond_estoc', 'diamond_flamebladedsword', 'diamond_heavymace',
                                'diamond_heavywarhammer', 'diamond_katzbalger', 'diamond_lochaberaxe',
                                'diamond_lucernhammer', 'diamond_morgenstern', 'diamond_chainmorgenstern',
                                'diamond_pike', 'diamond_ranseur', 'diamond_shortsword', 'diamond_stylet',
                                'diamond_zweihander', 'diamond_guisarme', 'diamond_ahlspiess'
                            ]):
                                # reconstruct recipe id
                                # e.g. data/overgeared/recipe/steel_sword_to_diamond_sword.json -> overgeared:steel_sword_to_diamond_sword
                                rel = n.split('data/', 1)[-1]
                                mod_id = rel.split('/')[0]
                                rec_name = rel.split('recipe/', 1)[-1].replace('.json', '')
                                rec_id = f"{mod_id}:{rec_name}"
                                recipes_found.append((rec_id, jar, d.get('type'), d.get('result')))
                        except:
                            pass
        except:
            pass

print(f"Total diamond weapon recipes in jars: {len(recipes_found)}")
for r in sorted(recipes_found):
    print(r)

