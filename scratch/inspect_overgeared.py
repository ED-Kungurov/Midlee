import json
import zipfile

jar = 'mods/overgeared-neoforge-1.21.1-1.6.20.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if name.startswith('data/overgeared/advancement/') and name.endswith('.json'):
            data = json.loads(z.read(name).decode('utf-8'))
            adv_id = name.replace('data/overgeared/advancement/', 'overgeared:').replace('.json', '')
            icon = data.get('display', {}).get('icon', {}).get('id', '')
            parent = data.get('parent')
            print(f"{adv_id} | icon: {icon} | parent: {parent}")
            if 'display' in data:
                print(f"   title: {data['display'].get('title')}")
                print(f"   criteria: {data.get('criteria')}")

