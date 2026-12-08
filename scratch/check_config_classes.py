import zipfile, subprocess

jar = 'mods/stoneycore-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for n in z.namelist():
        if 'config' in n.lower():
            z.extract(n, 'scratch')
            print("Extracted config:", n)

res = subprocess.run(['javap', '-p', 'scratch/banduty/stoneycore/platform/NeoForgeConfigHelper.class'], capture_output=True, text=True)
print("NeoForgeConfigHelper:")
print(res.stdout)

res2 = subprocess.run(['javap', '-p', 'scratch/banduty/stoneycore/platform/services/ConfigHelper.class'], capture_output=True, text=True)
print("ConfigHelper:")
print(res2.stdout)

