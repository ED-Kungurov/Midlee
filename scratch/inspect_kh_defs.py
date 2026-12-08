import zipfile, json

with zipfile.ZipFile('mods/knightsheraldry-neoforge-1.21.1-1.2.0.jar') as z:
    for n in z.namelist():
        if n.startswith('data/knightsheraldry/definitions/') or n.startswith('data/knightsheraldry/weapon_attributes/'):
            print(n)
            try:
                data = json.loads(z.read(n).decode('utf-8'))
                print(" ", list(data.keys()))
                content_str = json.dumps(data)
                if 'energy' in content_str.lower() or 'stamina' in content_str.lower():
                    print("  FOUND ENERGY/STAMINA:", n, content_str)
            except Exception as e:
                print("  error:", e)

