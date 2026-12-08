import os, subprocess

for root, dirs, files in os.walk('scratch'):
    for f in files:
        if f.endswith('.class'):
            p = os.path.join(root, f)
            res = subprocess.run(['javap', '-c', '-p', p], capture_output=True, text=True)
            if 'disableStamina' in res.stdout:
                print(f"Found disableStamina in {p}")
                for line in res.stdout.splitlines():
                    if 'disableStamina' in line:
                        print("  ", line)

