import java.io.File;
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
