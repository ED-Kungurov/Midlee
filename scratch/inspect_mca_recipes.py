import zipfile
import glob

mca_jar = glob.glob('mods/mca*.jar')[0]
with zipfile.ZipFile(mca_jar) as z:
    for name in ['data/mca/recipe/civil_registry.json', 'data/mca/recipe/villager_tracker.json']:
        print(f"=== {name} ===")
        print(z.read(name).decode('utf-8'))

