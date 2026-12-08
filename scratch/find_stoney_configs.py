import os

for root, dirs, files in os.walk('.'):
    for f in files:
        if 'stoney' in f.lower() or 'heraldry' in f.lower():
            print(os.path.join(root, f))

