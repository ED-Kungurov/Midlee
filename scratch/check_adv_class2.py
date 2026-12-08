import zipfile
import subprocess
import glob

jars = glob.glob(r'c:\Users\1\AppData\Roaming\Hearth\meta\libraries\net\neoforged\minecraft-client-patched\**\*.jar', recursive=True)
print("Found jars:", jars)
if jars:
    with zipfile.ZipFile(jars[0]) as z:
        z.extract('net/minecraft/advancements/Advancement.class', 'scratch')
    res = subprocess.run(['javap', '-constants', 'scratch/net/minecraft/advancements/Advancement.class'], capture_output=True, text=True)
    print(res.stdout[:3000])

