import json
import zipfile

reparent_map = {
    'encased_fan': 'create:andesite_casing',
    'lava_wheel_00000': 'create:water_wheel',
    'stressometer': 'create:shifting_gears',
    'stressometer_maxed': 'create:stressometer',
    'hand_crank_000': 'create:andesite_alloy',
    'mechanical_mixer': 'create:andesite_casing',
    'chute': 'create:andesite_casing',
    'burner': 'create:andesite_alloy',
    'brass': 'create:burner'
}

jar = 'mods/create-1.21.1-6.0.10.jar'
with zipfile.ZipFile(jar) as z:
    for name, new_parent in reparent_map.items():
        data = json.loads(z.read(f'data/create/advancement/{name}.json').decode('utf-8'))
        print(f"=== {name} ===")
        print(f"Old parent: {data.get('parent')} -> New parent: {new_parent}")
        data['parent'] = new_parent
        print(json.dumps(data, indent=2))

