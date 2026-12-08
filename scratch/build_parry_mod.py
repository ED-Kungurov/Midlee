import subprocess
import os
import zipfile

cp = ';'.join([
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/fancymodloader/loader/4.0.45/loader-4.0.45.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/mergetool/2.0.7/mergetool-2.0.7-api.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/neoforge/21.1.264/neoforge-21.1.264-universal.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/org/spongepowered/mixin/0.8.5/mixin-0.8.5.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/com/mojang/datafixerupper/8.0.16/datafixerupper-8.0.16.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-srg.jar',
    'mods/hackersandslashers-1.1.4-beta-6.1.jar',
    'mods/kubejs-neoforge-2101.7.2-build.377.jar'
])

bin_dir = 'scratch/bin'
os.makedirs(bin_dir, exist_ok=True)

# Compile java classes
files = [
    'scratch/src/com/parrypriorityfix/ParryPriorityFix.java',
    'scratch/src/com/parrypriorityfix/mixin/PlayerHelperMixin.java',
    'scratch/src/com/parrypriorityfix/mixin/ItemMixin.java',
    'scratch/src/com/parrypriorityfix/mixin/VirtualDataMapFileMixin.java',
    'scratch/src/com/parrypriorityfix/mixin/RegistryAccessContainerMixin.java'
]

cmd = ['javac', '-proc:none', '-cp', cp, '-d', bin_dir] + files
res = subprocess.run(cmd, capture_output=True, text=True)
print('Compile Exit code:', res.returncode)
if res.stdout: print('Compile STDOUT:', res.stdout)
if res.stderr: print('Compile STDERR:', res.stderr)
if res.returncode != 0:
    raise RuntimeError('Compilation failed!')

# Write mixin json
mixin_json = '''{
  "required": true,
  "minVersion": "0.8",
  "package": "com.parrypriorityfix.mixin",
  "compatibilityLevel": "JAVA_21",
  "mixins": [
    "ItemMixin",
    "RegistryAccessContainerMixin",
    "VirtualDataMapFileMixin"
  ],
  "client": [
    "PlayerHelperMixin"
  ],
  "injectors": {
    "defaultRequire": 1
  }
}'''

# Write neoforge.mods.toml
mods_toml = '''modLoader="javafml"
loaderVersion="[1,)"
license="MIT"

[[mods]]
modId="parry_priority_fix"
version="1.0.0"
displayName="Parry Priority Fix"
description="Ensures block and entity interactions take priority over weapon parrying, ensures copper pickaxe can harvest zinc ore, and prevents KubeJS registry access crash on world creation"

[[mixins]]
config="parry_priority_fix.mixins.json"

[[dependencies.parry_priority_fix]]
    modId="neoforge"
    type="required"
    versionRange="[21.1.0,)"
    ordering="NONE"
    side="BOTH"

[[dependencies.parry_priority_fix]]
    modId="hackersandslashers"
    type="optional"
    versionRange="[0,)"
    ordering="AFTER"
    side="BOTH"

[[dependencies.parry_priority_fix]]
    modId="kubejs"
    type="optional"
    versionRange="[0,)"
    ordering="AFTER"
    side="BOTH"
'''

# Build jar file
jar_path = 'mods/parry_priority_fix-1.0.0.jar'
with zipfile.ZipFile(jar_path, 'w', compression=zipfile.ZIP_DEFLATED) as z:
    z.writestr('META-INF/neoforge.mods.toml', mods_toml)
    z.writestr('parry_priority_fix.mixins.json', mixin_json)
    
    for root, dirs, fnames in os.walk(bin_dir):
        for fname in fnames:
            if fname.endswith('.class'):
                full_path = os.path.join(root, fname)
                rel_path = os.path.relpath(full_path, bin_dir).replace('\\', '/')
                z.write(full_path, rel_path)

print(f'Successfully built {jar_path}!')
with zipfile.ZipFile(jar_path, 'r') as z:
    for info in z.infolist():
        print(f'  {info.filename} ({info.file_size} bytes)')
