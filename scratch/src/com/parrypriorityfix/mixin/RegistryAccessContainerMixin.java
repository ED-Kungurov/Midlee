package com.parrypriorityfix.mixin;

import dev.latvian.mods.kubejs.util.RegistryAccessContainer;
import net.minecraft.core.Registry;
import net.minecraft.core.RegistryAccess;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.ModifyVariable;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

import java.util.HashMap;
import java.util.Map;

@Pseudo
@Mixin(value = RegistryAccessContainer.class, remap = false)
public class RegistryAccessContainerMixin {
    @ModifyVariable(method = "<init>", at = @At("HEAD"), argsOnly = true)
    private static RegistryAccess.Frozen parrypriorityfix$ensureBuiltins(RegistryAccess.Frozen access) {
        if (access == null || access.registry(Registries.ITEM).isPresent()) {
            return access;
        }
        return parrypriorityfix$mergeWithBuiltins(access);
    }

    @Inject(method = "access", at = @At("RETURN"), cancellable = true)
    private void parrypriorityfix$verifyAccess(CallbackInfoReturnable<RegistryAccess.Frozen> cir) {
        RegistryAccess.Frozen res = cir.getReturnValue();
        if (res != null && res.registry(Registries.ITEM).isEmpty()) {
            cir.setReturnValue(parrypriorityfix$mergeWithBuiltins(res));
        }
    }

    private static RegistryAccess.Frozen parrypriorityfix$mergeWithBuiltins(RegistryAccess.Frozen access) {
        Map<ResourceKey<? extends Registry<?>>, Registry<?>> map = new HashMap<>();
        BuiltInRegistries.REGISTRY.holders().forEach(holder -> {
            map.put(holder.key(), holder.value());
        });
        access.registries().forEach(entry -> {
            map.put(entry.key(), entry.value());
        });
        return new RegistryAccess.ImmutableRegistryAccess(map).freeze();
    }
}
