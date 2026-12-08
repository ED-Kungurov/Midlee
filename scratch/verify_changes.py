import subprocess, re

for script in [
    'kubejs/startup_scripts/main.js',
    'kubejs/client_scripts/main.js',
    'kubejs/server_scripts/main.js'
]:
    res = subprocess.run(['node', '-c', script], capture_output=True, text=True)
    if res.returncode != 0:
        print(f'SYNTAX ERROR in {script}: {res.stderr}')
    else:
        print(f'{script}: Syntax OK')
    with open(script, 'r', encoding='utf-8') as f:
        content = f.read()
        m = re.search(r'const REMOVED_ITEMS = \[(.*?)\];', content, re.DOTALL)
        if m:
            items = [line.strip().strip("',") for line in m.group(1).splitlines() if line.strip() and not line.strip().startswith('//')]
            print(f'  REMOVED_ITEMS count: {len(items)}, has sturdy_sheet: {"create:sturdy_sheet" in items}')
