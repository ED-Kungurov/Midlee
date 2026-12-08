with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if 'stoney' in line.lower() and 'structure' in line.lower():
            print(f"{i}: {line.strip()}")
        elif 'craftmans_forge' in line.lower():
            print(f"{i}: {line.strip()}")

