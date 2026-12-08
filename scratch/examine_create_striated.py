import zipfile
import json

jar = 'mods/create-1.21.1-6.0.10.jar'
with zipfile.ZipFile(jar) as z:
    cfg = json.loads(z.read('data/create/worldgen/configured_feature/striated_ores_overworld.json').decode('utf-8'))
    plc = json.loads(z.read('data/create/worldgen/placed_feature/striated_ores_overworld.json').decode('utf-8'))
    
print("=== PLACED FEATURE ===")
print(json.dumps(plc, indent=2))

print("\n=== CONFIGURED FEATURE (Summary) ===")
print(f"Type: {cfg.get('type')}")
print(f"Size: {cfg['config'].get('size')}")
print(f"Number of layer patterns: {len(cfg['config'].get('layer_patterns', []))}")
for i, pattern in enumerate(cfg['config'].get('layer_patterns', [])):
    blocks = []
    for layer in pattern:
        for target_group in layer.get('targets', []):
            for t in target_group:
                blocks.append(t['state']['Name'])
    print(f"  Pattern {i}: {set(blocks)}")

