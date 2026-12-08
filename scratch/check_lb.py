with open("kubejs/server_scripts/main.js", "r", encoding="utf-8") as f:
    for line in f:
        if 'leather_boots' in line:
            print(line.strip())

