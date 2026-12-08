import json
import zipfile
import re

with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    main_js = f.read()

# find recipes added in main.js
for item in ['propeller', 'encased_fan', 'mechanical_mixer', 'brass_ingot', 'blaze_burner', 'chute', 'hand_crank', 'stressometer']:
    matches = [line.strip() for line in main_js.splitlines() if item in line and ('event.shaped' in line or 'event.shapeless' in line or 'event.recipes' in line)]
    print(f"Recipes in main.js for {item}: {len(matches)}")
    for m in matches[:3]:
        print("  ", m)

