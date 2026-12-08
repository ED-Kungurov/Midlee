with open('kubejs/startup_scripts/main.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(865, 885):
    print(f"{i+1}: {lines[i].strip()}")

