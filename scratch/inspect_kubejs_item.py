import zipfile, subprocess

jar = 'mods/kubejs-neoforge-2101.7.2-build.377.jar'
with zipfile.ZipFile(jar) as z:
    for n in z.namelist():
        if 'ItemStack' in n and n.endswith('.class'):
            print('Found:', n)
            z.extract(n, 'scratch')
            res = subprocess.run(['javap', '-p', f'scratch/{n}'], capture_output=True, text=True)
            for line in res.stdout.splitlines():
                if 'remove' in line or 'getComponent' in line or 'setComponent' in line or 'has' in line:
                    print('  ', line)

