import zipfile, glob, subprocess

jars = glob.glob('mods/*entity_model_features*.jar')
with zipfile.ZipFile(jars[0]) as z:
    z.extract('traben/entity_model_features/models/animation/math/variables/VariableRegistry.class', 'scratch')

res = subprocess.run(['javap', '-c', '-p', 'scratch/traben/entity_model_features/models/animation/math/variables/VariableRegistry.class'], capture_output=True, text=True)
for line in res.stdout.splitlines():
    if 'lambda$' in line:
        print(line)
