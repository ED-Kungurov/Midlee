with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('REMOVED_ITEMS.forEach')
if idx != -1:
    print(text[idx-100:idx+800])

