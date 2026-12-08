import zipfile
import json

jar = 'mods/create-1.21.1-6.0.10.jar'
with zipfile.ZipFile(jar) as z:
    cfg = json.loads(z.read('data/create/worldgen/configured_feature/striated_ores_overworld.json').decode('utf-8'))

print("Config keys:", cfg.keys())
print("Config['config'] keys:", cfg['config'].keys())
print("Size:", cfg['config']['size'])
print("discard_chance_on_air_exposure:", cfg['config']['discard_chance_on_air_exposure'])
print("Number of patterns:", len(cfg['config']['layer_patterns']))
for i, pat in enumerate(cfg['config']['layer_patterns']):
    print(f"\n--- Pattern {i} (layers: {len(pat)}) ---")
    for j, layer in enumerate(pat):
        targets = [t['state']['Name'] for group in layer['targets'] for t in group]
        print(f"  Layer {j}: weight={layer['weight']}, min={layer['min_size']}, max={layer['max_size']}, targets={set(targets)}")

