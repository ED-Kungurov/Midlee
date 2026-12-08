import zipfile
import subprocess

jar = 'mods/stoneycore-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for name in z.namelist():
        if 'structure' in name.lower():
            print("stoneycore structure file:", name)
            if name.endswith('.class'):
                z.extract(name, 'scratch')
                res = subprocess.run(['javap', '-p', f'scratch/{name}'], capture_output=True, text=True)
                print(res.stdout[:1000])

