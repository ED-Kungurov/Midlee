import zipfile
import json
import glob
import re

items_to_remove = [
    'mca:needle_and_thread',
    'mca:comb',
    'mca:rose_gold_dust',
    'mca:rose_gold_block',
    'mca:wedding_ring_rg',
    'mca:engagement_ring_rg',
    'mca:rose_gold_ingot'
]

print("=== CHECKING MCA JAR FOR RECIPES ===")
mca_jar = glob.glob('mods/mca*.jar')[0]
with zipfile.ZipFile(mca_jar) as z:
    for name in z.namelist():
        if name.startswith('data/mca/recipe/'):
            content = z.read(name).decode('utf-8')
            for item in items_to_remove:
                if item in content:
                    print(f"Recipe in MCA {name}: mentions {item}")

print("\n=== CHECKING KUBEJS FOR REFERENCES ===")
for root_path in ['kubejs/server_scripts', 'kubejs/client_scripts', 'kubejs/startup_scripts', 'kubejs/data']:
    for path in glob.glob(f'{root_path}/**/*', recursive=True):
        if path.endswith(('.js', '.json')):
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    txt = f.read()
                    for item in items_to_remove:
                        if item in txt:
                            print(f"{path}: mentions {item}")
            except Exception:
                pass

