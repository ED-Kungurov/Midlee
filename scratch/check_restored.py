import os

for root, dirs, files in os.walk('kubejs/data'):
    for f in files:
        if 'apple_cows' in root or 'copper' in f:
            print(os.path.join(root, f))

