import zipfile, subprocess

jar = 'mods/kubejs-neoforge-2101.7.2-build.377.jar'
with zipfile.ZipFile(jar) as z:
    z.extract('dev/latvian/mods/kubejs/component/MutableDataComponentHolderFunctions.class', 'scratch')

res = subprocess.run(['javap', '-p', 'scratch/dev/latvian/mods/kubejs/component/MutableDataComponentHolderFunctions.class'], capture_output=True, text=True)
for line in res.stdout.splitlines():
    print(line)

