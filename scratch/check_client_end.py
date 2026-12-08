with open('kubejs/client_scripts/main.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(860, min(876, len(lines))):
    print(f"{i+1}: {lines[i].strip()}")

