import subprocess

cp = ';'.join([
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/fancymodloader/loader/4.0.45/loader-4.0.45.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/mergetool/2.0.7/mergetool-2.0.7-api.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/neoforge/21.1.264/neoforge-21.1.264-universal.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-srg.jar',
    'mods/overgeared-neoforge-1.21.1-1.6.20.jar'
])

res = subprocess.run(['javap', '-c', '-p', '-cp', cp, 'net.stirdrem.overgeared.item.ModItems'], capture_output=True, text=True)
lines = res.stdout.splitlines()
for i, line in enumerate(lines):
    if 'lambda$' in line and '24' in line:
        for l in lines[max(0, i):min(len(lines), i+15)]:
            print(l)
