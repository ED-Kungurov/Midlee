with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [line.strip() for line in text.splitlines() if 'c:plates' in line or 'c:iron_plates' in line or 'c:plates/iron' in line or 'iron_plate' in line]
print(f"Matches for iron_plate / plates: {len(matches)}")
for m in matches[:10]:
    print(" ", m)

