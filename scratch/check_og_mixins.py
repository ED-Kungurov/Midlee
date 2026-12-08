import subprocess

cp = ';'.join([
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/fancymodloader/loader/4.0.45/loader-4.0.45.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/mergetool/2.0.7/mergetool-2.0.7-api.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/neoforge/21.1.264/neoforge-21.1.264-universal.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-srg.jar',
    'mods/overgeared-neoforge-1.21.1-1.6.20.jar'
])

for cls in ['net.stirdrem.overgeared.mixin.ItemStackMixin', 'net.stirdrem.overgeared.mixin.IItemStackExtensionMixin']:
    res = subprocess.run(['javap', '-c', '-p', '-cp', cp, cls], capture_output=True, text=True)
    print(f'=== {cls} ===')
    print(res.stdout)
