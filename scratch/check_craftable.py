import os
import json
import zipfile

# Check recipes in kubejs and create jar
items_to_check = [
    'create:encased_fan',
    'create:mechanical_mixer',
    'create:brass_ingot',
    'create:blaze_burner',
    'create:chute',
    'create:copper_casing',
    'create:brass_casing',
    'create:hand_crank',
    'create:propeller',
    'create:polished_rose_quartz',
    'create:rose_quartz',
    'create:stressometer'
]

# Check if any recipe removal removes them
with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    main_js = f.read()

for item in items_to_check:
    in_removed = item in main_js[:main_js.find('const REMOVED_SET')]
    print(f"{item} in REMOVED_ITEMS: {in_removed}")

