for path in ['kubejs/client_scripts/main.js', 'kubejs/startup_scripts/main.js']:
    try:
        with open(path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        print(f"=== {path} ({len(lines)} lines) ===")
        for i, l in enumerate(lines):
            if 'REMOVED_ITEMS' in l or 'hide' in l.lower():
                print(f"Line {i+1}: {l.strip()[:80]}")
    except Exception as e:
        print(f"Error {path}: {e}")

