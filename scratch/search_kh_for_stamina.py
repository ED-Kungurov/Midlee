import zipfile

jar = 'mods/knightsheraldry-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for n in z.namelist():
        if n.endswith('.class'):
            data = z.read(n)
            if b'stamina' in data.lower() or b'energy' in data.lower():
                print(f"Found in: {n}")

