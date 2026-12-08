import subprocess

jars = 'mods/entity_model_features-3.3.12-1.21-neoforge.jar'
import zipfile
with zipfile.ZipFile(jars) as z:
    z.extract('traben/entity_model_features/models/animation/math/EMFMath.class', 'scratch')

res = subprocess.run(['javap', '-c', '-p', 'scratch/traben/entity_model_features/models/animation/math/EMFMath.class'], capture_output=True, text=True)
lines = res.stdout.splitlines()
for i, l in enumerate(lines):
    if 'isInGui' in l:
        print('\n'.join(lines[max(0, i-2):min(len(lines), i+20)]))
