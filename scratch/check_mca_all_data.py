import zipfile
import glob

items_to_remove = [
    'mca:needle_and_thread',
    'mca:comb',
    'mca:rose_gold_dust',
    'mca:rose_gold_block',
    'mca:wedding_ring_rg',
    'mca:engagement_ring_rg',
    'mca:rose_gold_ingot'
]

mca_jar = glob.glob('mods/mca*.jar')[0]
with zipfile.ZipFile(mca_jar) as z:
    for name in z.namelist():
        if name.startswith('data/mca/'):
            content = z.read(name).decode('utf-8', errors='ignore')
            for item in items_to_remove:
                if item in content:
                    print(f"MCA data file {name}: {item}")

