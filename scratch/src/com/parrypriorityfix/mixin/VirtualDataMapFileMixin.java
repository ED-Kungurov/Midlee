package com.parrypriorityfix.mixin;

import dev.latvian.mods.kubejs.script.data.VirtualDataMapFile;
import net.minecraft.core.Registry;
import net.minecraft.core.RegistryAccess;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceKey;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

import java.util.Optional;

@Pseudo
@Mixin(value = VirtualDataMapFile.class, remap = false)
public class VirtualDataMapFileMixin {
    @Redirect(
        method = "<init>",
        at = @At(
            value = "INVOKE",
            target = "Lnet/minecraft/core/RegistryAccess$Frozen;registryOrThrow(Lnet/minecraft/resources/ResourceKey;)Lnet/minecraft/core/Registry;",
            remap = false
        )
    )
    private Registry<?> parrypriorityfix$redirectRegistryOrThrow(RegistryAccess.Frozen instance, ResourceKey<? extends Registry<?>> key) {
        Optional<? extends Registry<?>> opt = instance.registry(key);
        if (opt.isPresent()) {
            return opt.get();
        }
        Registry<?> builtin = BuiltInRegistries.REGISTRY.get(key.location());
        if (builtin != null) {
            return builtin;
        }
        return instance.registryOrThrow(key);
    }
}
