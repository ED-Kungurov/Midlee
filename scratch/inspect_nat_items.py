import subprocess, zipfile

jar_path = 'mods/compatdelight-1.0.1.1.jar'
with zipfile.ZipFile(jar_path, 'r') as z:
    z.extract('net/fixerlink/compatdelight/compat/naturalistdelight/item/NaturalistModItems.class', 'scratch')

res = subprocess.run(['javap', '-p', '-c', 'scratch/net/fixerlink/compatdelight/compat/naturalistdelight/item/NaturalistModItems.class'], capture_output=True, text=True)
print(res.stdout)
