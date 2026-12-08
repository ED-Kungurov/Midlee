import zipfile, glob, subprocess

jars = glob.glob('mods/*entity_model_features*.jar')
with zipfile.ZipFile(jars[0]) as z:
    z.extract('traben/entity_model_features/models/animation/math/variables/VariableRegistry.class', 'scratch')

res = subprocess.run(['javap', '-c', '-p', '-v', 'scratch/traben/entity_model_features/models/animation/math/variables/VariableRegistry.class'], capture_output=True, text=True)
lines = res.stdout.splitlines()
for i, line in enumerate(lines):
    if any(k in line for k in ['is_first_person_hand', 'is_in_gui', 'is_player_first_person']):
        start = max(0, i - 15)
        end = min(len(lines), i + 40)
        print('\n'.join(lines[start:end]))
        print('='*50)
