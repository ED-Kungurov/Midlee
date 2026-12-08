import subprocess
import shutil
import os

code = '''import java.io.File;
import java.nio.file.Files;
import java.nio.file.StandardCopyOption;
import net.minecraft.nbt.NbtIo;
import net.minecraft.nbt.CompoundTag;

public class FixLevelDat {
    public static void main(String[] args) throws Exception {
        File levelDat = new File("saves/New World/level.dat");
        File levelDatOld = new File("saves/New World/level.dat_old");
        File bak = new File("saves/New World/level.dat.bak_woodlands");
        File bakOld = new File("saves/New World/level.dat_old.bak_woodlands");
        
        if (!bak.exists()) {
            Files.copy(levelDat.toPath(), bak.toPath(), StandardCopyOption.REPLACE_EXISTING);
            System.out.println("Backed up level.dat to level.dat.bak_woodlands");
        }
        if (levelDatOld.exists() && !bakOld.exists()) {
            Files.copy(levelDatOld.toPath(), bakOld.toPath(), StandardCopyOption.REPLACE_EXISTING);
            System.out.println("Backed up level.dat_old to level.dat_old.bak_woodlands");
        }
        
        CompoundTag tag = NbtIo.readCompressed(levelDat.toPath(), net.minecraft.nbt.NbtAccounter.unlimitedHeap());
        CompoundTag data = tag.getCompound("Data");
        CompoundTag wgs = data.getCompound("WorldGenSettings");
        CompoundTag dims = wgs.getCompound("dimensions");
        CompoundTag overworld = dims.getCompound("minecraft:overworld");
        CompoundTag generator = overworld.getCompound("generator");
        
        // Clean overworld biome_source to vanilla preset
        CompoundTag newBiomeSource = new CompoundTag();
        newBiomeSource.putString("type", "minecraft:multi_noise");
        newBiomeSource.putString("preset", "minecraft:overworld");
        generator.put("biome_source", newBiomeSource);
        
        NbtIo.writeCompressed(tag, levelDat.toPath());
        System.out.println("Successfully repaired level.dat!");
        
        if (levelDatOld.exists()) {
            CompoundTag tagOld = NbtIo.readCompressed(levelDatOld.toPath(), net.minecraft.nbt.NbtAccounter.unlimitedHeap());
            CompoundTag dataOld = tagOld.getCompound("Data");
            CompoundTag wgsOld = dataOld.getCompound("WorldGenSettings");
            CompoundTag dimsOld = wgsOld.getCompound("dimensions");
            CompoundTag overworldOld = dimsOld.getCompound("minecraft:overworld");
            CompoundTag generatorOld = overworldOld.getCompound("generator");
            
            CompoundTag newBiomeSourceOld = new CompoundTag();
            newBiomeSourceOld.putString("type", "minecraft:multi_noise");
            newBiomeSourceOld.putString("preset", "minecraft:overworld");
            generatorOld.put("biome_source", newBiomeSourceOld);
            
            NbtIo.writeCompressed(tagOld, levelDatOld.toPath());
            System.out.println("Successfully repaired level.dat_old!");
        }
    }
}
'''
with open('scratch/FixLevelDat.java', 'w') as f:
    f.write(code)

cp = ';'.join([
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-srg.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/neoforge/21.1.264/neoforge-21.1.264-universal.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/com/mojang/datafixerupper/8.0.16/datafixerupper-8.0.16.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/fancymodloader/loader/4.0.45/loader-4.0.45.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/it/unimi/dsi/fastutil/8.5.12/fastutil-8.5.12.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/com/google/guava/guava/32.1.2-jre/guava-32.1.2-jre.jar'
])

res = subprocess.run(['javac', '-cp', cp, 'scratch/FixLevelDat.java'], capture_output=True, text=True)
if res.returncode != 0:
    print('Compile error:', res.stderr)
else:
    res2 = subprocess.run(['java', '-cp', 'scratch;' + cp, 'FixLevelDat'], capture_output=True, text=True)
    print('Output:\n' + res2.stdout)
    if res2.stderr: print('Error:\n' + res2.stderr)
