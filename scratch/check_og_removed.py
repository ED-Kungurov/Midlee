with open("kubejs/server_scripts/main.js", "r", encoding="utf-8") as f:
    lines = f.readlines()

for line in lines[3:875]:
    if 'overgeared' in line:
        print(line.strip())

