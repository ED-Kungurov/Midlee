import json
import zipfile

jar = 'mods/irons_artifice-1.21.1-1.1.1.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if name.startswith('data/irons_artifice/advancement/') and name.endswith('.json'):
            data = json.loads(z.read(name).decode('utf-8'))
            adv_id = name.replace('data/irons_artifice/advancement/', 'irons_artifice:').replace('.json', '')
            icon = data.get('display', {}).get('icon', {}).get('id', '')
            parent = data.get('parent')
            print(f"{adv_id} | icon: {icon} | parent: {parent}")

