with open('kubejs/startup_scripts/main.js', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if 'REMOVED_ITEMS' in line:
            print(f"{i}: {line.strip()[:80]}")

