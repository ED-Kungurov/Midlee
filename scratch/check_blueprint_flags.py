import os, json

with open('scratch/test_candidates.py', 'r', encoding='utf-8') as f:
    code = f.read()
exec(compile(code, 'test_candidates.py', 'exec'))

for fpath in sorted(proposals.keys()):
    kjs_path = os.path.join('kubejs/data/overgeared_epic_knights/recipe', fpath.replace('data/overgeared_epic_knights/recipe/', ''))
    with open(kjs_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        bp = data.get('blueprint')
        req = data.get('requires_blueprint')
        print(f"{os.path.basename(fpath)}: blueprint={bp}, requires_blueprint={req}")

