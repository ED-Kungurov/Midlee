import zipfile
import glob

mca_jar = glob.glob('mods/mca*.jar')[0]
with zipfile.ZipFile(mca_jar) as z:
    for name in z.namelist():
        if 'trade' in name.lower() or 'villager' in name.lower():
            if name.endswith('.json'):
                content = z.read(name).decode('utf-8', errors='ignore')
                for item in ['rose_gold', 'needle_and_thread', 'comb', 'wedding_ring_rg', 'engagement_ring_rg']:
                    if item in content:
                        print(f"File {name} mentions {item}")

