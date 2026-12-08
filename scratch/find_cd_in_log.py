with open('logs/latest.log', 'r', encoding='utf-8', errors='ignore') as f:
    lines = f.readlines()

for line in lines:
    if 'compatdelight:' in line:
        print(line.strip())
