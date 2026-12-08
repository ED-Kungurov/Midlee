for path in [
    'kubejs/server_scripts/main.js',
    'kubejs/client_scripts/main.js',
    'kubejs/startup_scripts/main.js'
]:
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    target = "'compatdelight:wither_rose_shake',"
    if target in content:
        print(f"Target found in {path}")
    else:
        print(f"Target NOT found in {path}")

