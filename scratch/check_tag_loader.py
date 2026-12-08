import subprocess

cp = ';'.join([
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/fancymodloader/loader/4.0.45/loader-4.0.45.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/mergetool/2.0.7/mergetool-2.0.7-api.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/neoforge/21.1.264/neoforge-21.1.264-universal.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-srg.jar'
])

res = subprocess.run(['javap', '-p', '-cp', cp, 'net.minecraft.tags.TagFile'], capture_output=True, text=True)
print(res.stdout)
res2 = subprocess.run(['javap', '-p', '-cp', cp, 'net.minecraft.tags.TagLoader'], capture_output=True, text=True)
print(res2.stdout)
