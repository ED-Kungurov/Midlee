import zipfile
import subprocess

jar = 'mods/stoneycore-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    z.extract('banduty/stoneycore/items/custom/blueprint/BlueprintItem.class', 'scratch')
    res = subprocess.run(['javap', '-p', 'scratch/banduty/stoneycore/items/custom/blueprint/BlueprintItem.class'], capture_output=True, text=True)
    print(res.stdout)

