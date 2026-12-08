import os

for root, dirs, files in os.walk('kubejs/data/kubejs'):
    for f in files:
        print(os.path.join(root, f))

