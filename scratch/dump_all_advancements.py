import zipfile
import json

mods = {
    'create': 'mods/create-1.21.1-6.0.10.jar',
    'irons_artifice': 'mods/irons_artifice-1.21.1-1.1.1.jar',
    'mowziesmobs': 'mods/mowziesmobs-1.21.1-1.8.2.jar',
    'block_factorys_bosses': 'mods/block_factorys_bosses-2.1.2-neo-1.21.1.jar',
    'overgeared': 'mods/overgeared-neoforge-1.21.1-1.6.20.jar'
}

with open('scratch/advancements_dump.txt', 'w', encoding='utf-8') as out:
    for mod_name, jar_path in mods.items():
        out.write(f'============================== {mod_name} ==============================\n')
        with zipfile.ZipFile(jar_path) as z:
            for name in sorted(z.namelist()):
                if 'advancement' in name and name.endswith('.json'):
                    try:
                        data = json.loads(z.read(name).decode('utf-8'))
                        if 'display' in data:
                            icon = data['display'].get('icon', {})
                            title = data['display'].get('title', '')
                            parent = data.get('parent', 'ROOT')
                            criteria = list(data.get('criteria', {}).keys())
                            out.write(f'{name}\n')
                            out.write(f'  Parent: {parent}\n')
                            out.write(f'  Icon: {icon}\n')
                            out.write(f'  Title: {title}\n')
                            out.write(f'  Criteria: {criteria}\n')
                            for c_name, c_val in data.get('criteria', {}).items():
                                trigger = c_val.get('trigger', '')
                                conditions = c_val.get('conditions', {})
                                out.write(f'    [{c_name}] trigger={trigger} conditions={conditions}\n')
                    except Exception as e:
                        pass

