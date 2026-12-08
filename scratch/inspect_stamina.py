import zipfile, subprocess

jar = 'mods/stoneycore-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for n in z.namelist():
        if 'stamina' in n.lower():
            z.extract(n, 'scratch')
            print("Extracted:", n)

res = subprocess.run(['javap', '-p', 'scratch/banduty/stoneycore/stamina/StaminaUtil.class'], capture_output=True, text=True)
print("StaminaUtil:")
print(res.stdout)

res2 = subprocess.run(['javap', '-p', 'scratch/banduty/stoneycore/stamina/StaminaHelper.class'], capture_output=True, text=True)
print("StaminaHelper:")
print(res2.stdout)

