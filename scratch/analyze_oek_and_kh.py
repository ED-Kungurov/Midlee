import re

with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

current_recipe = []
in_recipe = False
recipes = []

for i, line in enumerate(lines):
    if 'event.custom({' in line:
        in_recipe = True
        current_recipe = [(i + 1, line)]
    elif in_recipe:
        current_recipe.append((i + 1, line))
        if line.strip().startswith('});'):
            in_recipe = False
            rec_text = ''.join(l[1] for l in current_recipe)
            if 'need_quenching: true' in rec_text:
                recipes.append((current_recipe[0][0], rec_text))

print(f'Found {len(recipes)} recipes with need_quenching: true')
for line_no, r in recipes:
    res = re.search(r'result:\s*\{\s*id:\s*[\'"]([^\'"]+)[\'"]', r)
    res_id = res.group(1) if res else "UNKNOWN"
    print(f'Line {line_no}: result = {res_id}')
