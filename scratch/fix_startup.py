mca_items_to_add = [
    "    // --- MCA (Removed Items) ---",
    "    'mca:needle_and_thread',",
    "    'mca:comb',",
    "    'mca:rose_gold_dust',",
    "    'mca:rose_gold_block',",
    "    'mca:wedding_ring_rg',",
    "    'mca:engagement_ring_rg',",
    "    'mca:rose_gold_ingot',"
]
mca_items_str = "\n".join(mca_items_to_add)

with open('kubejs/startup_scripts/main.js', 'r', encoding='utf-8') as f:
    content = f.read()

idx = content.find("];\n\nconst ALL_CREATIVE_TABS")
if idx == -1:
    idx = content.find("];\r\n\r\nconst ALL_CREATIVE_TABS")

if idx != -1:
    content = content[:idx] + mca_items_str + "\n" + content[idx:]
    with open('kubejs/startup_scripts/main.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Successfully inserted into startup_scripts/main.js")
else:
    print("Could not find insertion point!")

