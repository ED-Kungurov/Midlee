import net.minecraft.core.registries.BuiltInRegistries;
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
