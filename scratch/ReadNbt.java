import java.io.File;
import net.minecraft.nbt.NbtIo;
import net.minecraft.nbt.CompoundTag;

public class ReadNbt {
    public static void main(String[] args) throws Exception {
        CompoundTag tag = NbtIo.readCompressed(new File("saves/New World/level.dat").toPath(), net.minecraft.nbt.NbtAccounter.unlimitedHeap());
        CompoundTag data = tag.getCompound("Data");
        CompoundTag wgs = data.getCompound("WorldGenSettings");
        CompoundTag dims = wgs.getCompound("dimensions");
        CompoundTag overworld = dims.getCompound("minecraft:overworld");
        System.out.println("overworld tag: " + overworld);
    }
}
