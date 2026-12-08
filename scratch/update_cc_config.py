with open('config/caverns_and_chasms-common.toml', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace('"Placeable items" = true', '"Placeable items" = false')

with open('config/caverns_and_chasms-common.toml', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated config/caverns_and_chasms-common.toml')

