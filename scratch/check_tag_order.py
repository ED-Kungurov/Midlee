import subprocess

cp = ';'.join([
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/fancymodloader/loader/4.0.45/loader-4.0.45.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/mergetool/2.0.7/mergetool-2.0.7-api.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/neoforge/21.1.264/neoforge-21.1.264-universal.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-srg.jar'
])

# Check TagLoader.load method to see how it loads and merges files
res = subprocess.run(['javap', '-c', '-p', '-cp', cp, 'net.minecraft.tags.TagLoader'], capture_output=True, text=True)
lines = res.stdout.splitlines()
recording = False
for line in lines:
    if 'load(' in line: recording = True
    elif recording and line.startswith('  public ') and '(' in line: break
    if recording: print(line)
