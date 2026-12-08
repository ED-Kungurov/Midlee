with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if 'replaceInput' in line:
            print(f"{i}: {line.strip()}")

