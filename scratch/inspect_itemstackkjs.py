import subprocess

res = subprocess.run(['javap', '-p', 'scratch/dev/latvian/mods/kubejs/core/ItemStackKJS.class'], capture_output=True, text=True)
for line in res.stdout.splitlines():
    print(line)

