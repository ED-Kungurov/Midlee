import java.io.File;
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
