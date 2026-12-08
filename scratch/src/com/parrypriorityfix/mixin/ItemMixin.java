package com.parrypriorityfix.mixin;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.block.state.BlockState;

@Mixin(Item.class)
public abstract class ItemMixin {

    @Inject(method = "isCorrectToolForDrops(Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/level/block/state/BlockState;)Z", at = @At("HEAD"), cancellable = true)
    private void onIsCorrectToolForDrops(ItemStack stack, BlockState state, CallbackInfoReturnable<Boolean> cir) {
        if (stack == null || stack.isEmpty() || state == null) {
            return;
        }

        ResourceLocation itemId = BuiltInRegistries.ITEM.getKey(stack.getItem());
        if (itemId != null && "copper_pickaxe".equals(itemId.getPath())) {
            ResourceLocation blockId = BuiltInRegistries.BLOCK.getKey(state.getBlock());
            if (blockId != null) {
                String ns = blockId.getNamespace();
                String path = blockId.getPath();
                if ("create".equals(ns)) {
                    if ("zinc_ore".equals(path)
                            || "deepslate_zinc_ore".equals(path)
                            || "raw_zinc_block".equals(path)
                            || "zinc_block".equals(path)) {
                        cir.setReturnValue(true);
                        return;
                    }
                }
                if ("minecraft".equals(ns)) {
                    if ("iron_ore".equals(path)
                            || "deepslate_iron_ore".equals(path)
                            || "raw_iron_block".equals(path)
                            || "iron_block".equals(path)) {
                        cir.setReturnValue(true);
                        return;
                    }
                }
            }
        }
    }

    @Inject(method = "getDestroySpeed(Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/level/block/state/BlockState;)F", at = @At("RETURN"), cancellable = true)
    private void onGetDestroySpeed(ItemStack stack, BlockState state, CallbackInfoReturnable<Float> cir) {
        if (stack == null || stack.isEmpty() || state == null) {
            return;
        }

        ResourceLocation itemId = BuiltInRegistries.ITEM.getKey(stack.getItem());
        if (itemId != null && "copper_pickaxe".equals(itemId.getPath())) {
            ResourceLocation blockId = BuiltInRegistries.BLOCK.getKey(state.getBlock());
            if (blockId != null && "create".equals(blockId.getNamespace())) {
                String path = blockId.getPath();
                if ("zinc_ore".equals(path)
                        || "deepslate_zinc_ore".equals(path)
                        || "raw_zinc_block".equals(path)
                        || "zinc_block".equals(path)) {
                    if (cir.getReturnValue() <= 1.0F) {
                        cir.setReturnValue(5.0F);
                    }
                }
            }
        }
    }
}
