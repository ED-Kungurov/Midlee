import json
import zipfile

jar = 'mods/block_factorys_bosses-2.1.2-neo-1.21.1.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if name.startswith('data/block_factorys_bosses/advancement/') and name.endswith('.json'):
            data = json.loads(z.read(name).decode('utf-8'))
            if 'display' in data:
                adv_id = name.replace('data/block_factorys_bosses/advancement/', 'block_factorys_bosses:').replace('.json', '')
                icon = data.get('display', {}).get('icon', {}).get('id', '')
                parent = data.get('parent')
                title = data['display'].get('title')
                print(f"{adv_id} | icon: {icon} | parent: {parent} | title: {title}")

