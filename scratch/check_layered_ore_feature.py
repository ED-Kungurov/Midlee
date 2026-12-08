import zipfile
import subprocess

jar = 'mods/create-1.21.1-6.0.10.jar'
with zipfile.ZipFile(jar) as z:
    z.extract('com/simibubi/create/infrastructure/worldgen/LayeredOreFeature.class', 'scratch')
    res = subprocess.run(['javap', '-c', 'scratch/com/simibubi/create/infrastructure/worldgen/LayeredOreFeature.class'], capture_output=True, text=True)
    print(res.stdout[:2000])

