import subprocess

res = subprocess.run(['javap', '-v', 'scratch/traben/entity_model_features/models/animation/math/variables/VariableRegistry.class'], capture_output=True, text=True)
lines = res.stdout.splitlines()
in_bm = False
for i, l in enumerate(lines):
    if 'BootstrapMethods:' in l:
        in_bm = True
    if in_bm:
        if 'Method traben/entity_model_features/' in l or 'Method net/minecraft/' in l:
            print(lines[i-1].strip(), '->', l.strip())
