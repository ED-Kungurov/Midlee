import zipfile, json

jar = 'mods/knightsheraldry-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for n in z.namelist():
        if n.endswith('.json'):
            try:
                data = json.loads(z.read(n).decode('utf-8'))
                if isinstance(data, dict):
                    if 'hungerDrainMultiplier' in data or 'stamina' in str(data).lower():
                        print(f"File {n}: hungerDrainMultiplier={data.get('hungerDrainMultiplier')}")
            except:
                pass

