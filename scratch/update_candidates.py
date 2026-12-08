import os, zipfile, json, re

with open('scratch/test_candidates.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace heavymace_blade patterns
text = re.sub(
    r"proposals\['data/overgeared_epic_knights/recipe/forging/heavymace_blade/copper_heavymace_blade\.json'\] = \([\s\S]*?\)",
    """proposals['data/overgeared_epic_knights/recipe/forging/heavymace_blade/copper_heavymace_blade.json'] = (
    ['###', ' # '],
    {'#': {'item': 'overgeared:heated_copper_ingot'}},
    'overgeared_epic_knights:copper_heavymace_blade'
)""",
    text
)

text = re.sub(
    r"proposals\['data/overgeared_epic_knights/recipe/forging/heavymace_blade/iron_heavymace_blade\.json'\] = \([\s\S]*?\)",
    """proposals['data/overgeared_epic_knights/recipe/forging/heavymace_blade/iron_heavymace_blade.json'] = (
    ['###', ' # '],
    {'#': {'item': 'overgeared:heated_iron_ingot'}},
    'overgeared_epic_knights:iron_heavymace_blade'
)""",
    text
)

text = re.sub(
    r"proposals\['data/overgeared_epic_knights/recipe/forging/heavymace_blade/steel_heavymace_blade\.json'\] = \([\s\S]*?\)",
    """proposals['data/overgeared_epic_knights/recipe/forging/heavymace_blade/steel_heavymace_blade.json'] = (
    ['###', ' # '],
    {'#': {'item': 'overgeared:heated_steel_ingot'}},
    'overgeared_epic_knights:steel_heavymace_blade'
)""",
    text
)

# Replace francisca_axe_blade pattern
text = re.sub(
    r"proposals\['data/overgeared_epic_knights/recipe/addon/forging/francisca_axe_blade/steel_francisca_axe_blade\.json'\] = \([\s\S]*?\)",
    """proposals['data/overgeared_epic_knights/recipe/addon/forging/francisca_axe_blade/steel_francisca_axe_blade.json'] = (
    ['II', 'N '],
    {'I': {'item': 'overgeared:heated_steel_ingot'}, 'N': {'item': 'overgeared:steel_nugget'}},
    'overgeared_epic_knights:steel_francisca_axe_blade'
)""",
    text
)

with open('scratch/test_candidates.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated test_candidates.py")

