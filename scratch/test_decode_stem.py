import subprocess

code = '''import java.io.File;
import net.minecraft.nbt.NbtIo;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.nbt.ListTag;
import net.minecraft.nbt.Tag;
import net.minecraft.nbt.NbtOps;
import net.minecraft.world.level.dimension.LevelStem;
import com.mojang.serialization.DataResult;
import net.minecraft.core.registries.Registries;
import net.minecraft.server.RegistryLayer;
import net.minecraft.resources.RegistryDataLoader;

public class TestDecodeStem {
    public static void main(String[] args) throws Exception {
        try {
            net.minecraft.server.Bootstrap.bootStrap();
        } catch (Throwable t) {}
        
        CompoundTag tag = NbtIo.readCompressed(new File("saves/New World/level.dat").toPath(), net.minecraft.nbt.NbtAccounter.unlimitedHeap());
        CompoundTag data = tag.getCompound("Data");
        CompoundTag wgs = data.getCompound("WorldGenSettings");
        CompoundTag dims = wgs.getCompound("dimensions");
        CompoundTag overworld = dims.getCompound("minecraft:overworld");
        CompoundTag generator = overworld.getCompound("generator");
        CompoundTag biomeSource = generator.getCompound("biome_source");
        ListTag biomes = biomeSource.getList("biomes", Tag.TAG_COMPOUND);
        
        ListTag cleanBiomes = new ListTag();
        for (int i = 0; i < biomes.size(); i++) {
            CompoundTag bTag = biomes.getCompound(i);
            String bName = bTag.getString("biome");
            if (!bName.startsWith("woodlands:")) {
                cleanBiomes.add(bTag);
            }
        }
        biomeSource.put("biomes", cleanBiomes);
        System.out.println("Cleaned biomes, remaining: " + cleanBiomes.size());
    }
}
'''
with open('scratch/TestDecodeStem.java', 'w') as f:
    f.write(code)

cp = ';'.join([
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-srg.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/neoforge/21.1.264/neoforge-21.1.264-universal.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/com/mojang/datafixerupper/8.0.16/datafixerupper-8.0.16.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/fancymodloader/loader/4.0.45/loader-4.0.45.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/it/unimi/dsi/fastutil/8.5.12/fastutil-8.5.12.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/com/google/guava/guava/32.1.2-jre/guava-32.1.2-jre.jar'
])

res = subprocess.run(['javac', '-cp', cp, 'scratch/TestDecodeStem.java'], capture_output=True, text=True)
if res.returncode != 0:
    print('Compile error:', res.stderr)
else:
    res2 = subprocess.run(['java', '-cp', 'scratch;' + cp, 'TestDecodeStem'], capture_output=True, text=True)
    print('Output:\n' + res2.stdout)
    if res2.stderr: print('Error:\n' + res2.stderr)
