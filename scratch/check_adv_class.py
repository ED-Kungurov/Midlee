import zipfile
import subprocess
import os

jar = r'c:\Users\1\AppData\Roaming\Hearth\meta\libraries\net\minecraft\client\1.21.1-20240808.144430\client-1.21.1-20240808.144430-extra.jar'
with zipfile.ZipFile(jar) as z:
    z.extract('net/minecraft/advancements/Advancement.class', 'scratch/net')

res = subprocess.run(['javap', '-p', '-c', 'scratch/net/net/minecraft/advancements/Advancement.class'], capture_output=True, text=True)
print(res.stdout[:2000])

