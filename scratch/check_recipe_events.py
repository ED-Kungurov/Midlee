with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

# let's search for ServerEvents.recipes
import re
print("Occurrences of ServerEvents.recipes:")
for m in re.finditer(r'ServerEvents\.recipes\((.*?)\=\>', text):
    start = m.start()
    print(text[start:start+200])

