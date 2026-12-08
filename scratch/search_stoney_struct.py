import os

for root, dirs, files in os.walk('.'):
    if '.git' in root or '.system_generated' in root:
        continue
    for f in files:
        if f.endswith(('.js', '.json', '.toml', '.txt')):
            path = os.path.join(root, f)
            try:
                with open(path, 'r', encoding='utf-8') as file:
                    txt = file.read()
                    if 'stoney' in txt.lower() and 'structure' in txt.lower():
                        print(f"Found in {path}")
            except Exception:
                pass

