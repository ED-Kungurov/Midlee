import subprocess
import os

os.makedirs('scratch/src/com/parrypriorityfix/mixin', exist_ok=True)

vdm_mixin = '''package com.parrypriorityfix.mixin;

import dev.latvian.mods.kubejs.script.data.VirtualDataMapFile;
import net.minecraft.core.Registry;
import net.minecraft.core.RegistryAccess;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceKey;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

import java.util.Optional;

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
'''
with open('scratch/src/com/parrypriorityfix/mixin/VirtualDataMapFileMixin.java', 'w') as f:
    f.write(vdm_mixin)

rac_mixin = '''package com.parrypriorityfix.mixin;

import dev.latvian.mods.kubejs.util.RegistryAccessContainer;
import net.minecraft.core.Registry;
import net.minecraft.core.RegistryAccess;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.ModifyVariable;

import java.util.HashMap;
import java.util.Map;

@Mixin(value = RegistryAccessContainer.class, remap = false)
public class RegistryAccessContainerMixin {
    @ModifyVariable(method = "<init>", at = @At("HEAD"), argsOnly = true)
    private static RegistryAccess.Frozen parrypriorityfix$ensureBuiltins(RegistryAccess.Frozen access) {
        if (access == null || access.registry(Registries.ITEM).isPresent()) {
            return access;
        }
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
'''
with open('scratch/src/com/parrypriorityfix/mixin/RegistryAccessContainerMixin.java', 'w') as f:
    f.write(rac_mixin)

cp = ';'.join([
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/fancymodloader/loader/4.0.45/loader-4.0.45.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/mergetool/2.0.7/mergetool-2.0.7-api.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/neoforged/neoforge/21.1.264/neoforge-21.1.264-universal.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/org/spongepowered/mixin/0.8.5/mixin-0.8.5.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/com/mojang/datafixerupper/8.0.16/datafixerupper-8.0.16.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-srg.jar',
    'mods/kubejs-neoforge-2101.7.2-build.377.jar'
])

files = [
    'scratch/src/com/parrypriorityfix/mixin/VirtualDataMapFileMixin.java',
    'scratch/src/com/parrypriorityfix/mixin/RegistryAccessContainerMixin.java'
]

cmd = ['javac', '-proc:none', '-cp', cp, '-d', 'scratch/bin'] + files
res = subprocess.run(cmd, capture_output=True, text=True)
print('Compile Exit code:', res.returncode)
if res.stdout: print('Compile STDOUT:', res.stdout)
if res.stderr: print('Compile STDERR:', res.stderr)
