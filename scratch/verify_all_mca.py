items = [
    'mca:needle_and_thread',
    'mca:comb',
    'mca:rose_gold_dust',
    'mca:rose_gold_block',
    'mca:wedding_ring_rg',
    'mca:engagement_ring_rg',
    'mca:rose_gold_ingot'
]

for path in [
    'kubejs/server_scripts/main.js',
    'kubejs/client_scripts/main.js',
    'kubejs/startup_scripts/main.js'
]:
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    missing = [i for i in items if i not in content]
    print(f"{path}: missing {len(missing)} items (missing: {missing})")

