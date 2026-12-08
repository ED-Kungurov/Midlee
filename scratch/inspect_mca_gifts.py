import zipfile
import glob

mca_jar = glob.glob('mods/mca*.jar')[0]
with zipfile.ZipFile(mca_jar) as z:
    for name in ['data/mca/gifts/rich_blocks.json', 'data/mca/gifts/rich_ores.json']:
        print(f"=== {name} ===")
        print(z.read(name).decode('utf-8'))

