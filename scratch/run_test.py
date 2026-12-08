import subprocess

code = '''import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.RegistryAccess;
import net.minecraft.server.RegistryLayer;
import net.minecraft.core.registries.Registries;

public class Test {
    public static void main(String[] args) {
        try {
            net.minecraft.server.Bootstrap.bootStrap();
        } catch (Throwable t) {}
        System.out.println("Builtin has item: " + BuiltInRegistries.REGISTRY.get(Registries.ITEM.location()));
        System.out.println("Static access has item: " + RegistryLayer.createRegistryAccess().compositeAccess().registry(Registries.ITEM).isPresent());
        System.out.println("DIMENSIONS loading has item: " + RegistryLayer.createRegistryAccess().getAccessForLoading(RegistryLayer.DIMENSIONS).registry(Registries.ITEM).isPresent());
    }
}
'''
with open('scratch/Test.java', 'w') as f:
    f.write(code)

cp = ';'.join([
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-srg.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/neoforge/21.1.264/neoforge-21.1.264-universal.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/com/mojang/datafixerupper/8.0.16/datafixerupper-8.0.16.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/fancymodloader/loader/4.0.45/loader-4.0.45.jar'
])

res = subprocess.run(['javac', '-cp', cp, 'scratch/Test.java'], capture_output=True, text=True)
if res.returncode != 0:
    print('Compile error:', res.stderr)
else:
    res2 = subprocess.run(['java', '-cp', 'scratch;' + cp, 'Test'], capture_output=True, text=True)
    print('Output:\n' + res2.stdout)
    if res2.stderr: print('Error:\n' + res2.stderr)
