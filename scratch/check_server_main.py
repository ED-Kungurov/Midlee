with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines in server main.js: {len(lines)}")
for i in range(len(lines)):
    if 'REMOVED_ITEMS' in lines[i]:
        print(f"Line {i+1}: {lines[i].strip()[:80]}")

