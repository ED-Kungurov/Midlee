import re

with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

declarations = {}
for idx, line in enumerate(lines):
    # Match var, let, const declarations at line start or indentation
    matches = re.findall(r'\b(var|let|const)\s+([a-zA-Z0-9_$]+)\b', line)
    for decl_type, var_name in matches:
        if var_name not in declarations:
            declarations[var_name] = []
        declarations[var_name].append((idx + 1, decl_type, line.strip()))

print('Variables declared multiple times in server_scripts/main.js:')
for var_name, decl_list in declarations.items():
    if len(decl_list) > 1:
        # Check if they are in different scopes or same
        print(f'=== {var_name} ({len(decl_list)} times) ===')
        for line_num, d_type, code in decl_list[:6]:
            print(f'  L{line_num} [{d_type}]: {code}')
