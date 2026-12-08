import zipfile, subprocess, os

jar = 'mods/stoneycore-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for n in z.namelist():
        if n.endswith('.class'):
            data = z.read(n)
            if b'disableStamina' in data:
                print(f"disableStamina found in: {n}")
            if b'Stamina' in data or b'stamina' in data:
                # only if not in stamina package
                if not n.startswith('banduty/stoneycore/stamina/'):
                    print(f"Stamina referenced in: {n}")

