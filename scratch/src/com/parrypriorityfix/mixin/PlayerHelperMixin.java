package com.parrypriorityfix.mixin;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

import net.dndats.hackersandslashers.utils.helper.PlayerHelper;
import net.minecraft.client.Minecraft;
import net.minecraft.core.BlockPos;
import net.minecraft.tags.BlockTags;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.monster.Enemy;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.AxeItem;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.BoneMealItem;
import net.minecraft.world.item.BucketItem;
import net.minecraft.world.item.FlintAndSteelItem;
import net.minecraft.world.item.HoeItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.LeadItem;
import net.minecraft.world.item.NameTagItem;
import net.minecraft.world.item.ShearsItem;
import net.minecraft.world.item.ShovelItem;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.BedBlock;
import net.minecraft.world.level.block.BellBlock;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.ButtonBlock;
import net.minecraft.world.level.block.CakeBlock;
import net.minecraft.world.level.block.CandleBlock;
import net.minecraft.world.level.block.CandleCakeBlock;
import net.minecraft.world.level.block.CaveVinesBlock;
import net.minecraft.world.level.block.ChiseledBookShelfBlock;
import net.minecraft.world.level.block.ComposterBlock;
import net.minecraft.world.level.block.CrafterBlock;
import net.minecraft.world.level.block.DaylightDetectorBlock;
import net.minecraft.world.level.block.DiodeBlock;
import net.minecraft.world.level.block.DoorBlock;
import net.minecraft.world.level.block.FenceGateBlock;
import net.minecraft.world.level.block.FlowerPotBlock;
import net.minecraft.world.level.block.JukeboxBlock;
import net.minecraft.world.level.block.LecternBlock;
import net.minecraft.world.level.block.LeverBlock;
import net.minecraft.world.level.block.NoteBlock;
import net.minecraft.world.level.block.RedStoneWireBlock;
import net.minecraft.world.level.block.RespawnAnchorBlock;
import net.minecraft.world.level.block.SweetBerryBushBlock;
import net.minecraft.world.level.block.TrapDoorBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.EntityHitResult;
import net.minecraft.world.phys.HitResult;

@Mixin(PlayerHelper.class)
public class PlayerHelperMixin {

    @Inject(method = "isPointingAtInteractable", at = @At("HEAD"), cancellable = true)
    private static void onIsPointingAtInteractable(Player player, CallbackInfoReturnable<Boolean> cir) {
        if (player == null) {
            cir.setReturnValue(false);
            return;
        }

        Level level = player.level();
        HitResult hitResult = null;
        if (level.isClientSide()) {
            hitResult = Minecraft.getInstance().hitResult;
        }
        if (hitResult == null || hitResult.getType() == HitResult.Type.MISS) {
            hitResult = player.pick(5.0d, 0.0f, false);
        }

        // 1. Aiming at Entity (NPCs, Villagers, MCA villagers, horses, animals, item frames, etc.)
        if (hitResult.getType() == HitResult.Type.ENTITY && hitResult instanceof EntityHitResult entityHit) {
            Entity target = entityHit.getEntity();
            if (target != null && target.isAlive()) {
                // Non-enemy entities take priority for interaction (talk, ride, trade, feed, lead)
                if (!(target instanceof Enemy)) {
                    cir.setReturnValue(true);
                    return;
                }
            }
        }

        // 2. Aiming at Block
        if (hitResult.getType() == HitResult.Type.BLOCK && hitResult instanceof BlockHitResult blockHit) {
            BlockPos pos = blockHit.getBlockPos();
            BlockState state = level.getBlockState(pos);
            Block block = state.getBlock();

            // 2a. Block Entity (containers, crafting machines, modded workstations, etc.)
            if (level.getBlockEntity(pos) != null) {
                cir.setReturnValue(true);
                return;
            }

            // 2b. MenuProvider (Crafting table, anvil, stonecutter, smithing table, loom, etc.)
            if (state.getMenuProvider(level, pos) != null) {
                cir.setReturnValue(true);
                return;
            }

            // 2c. Doors, trapdoors, fence gates, levers, buttons, repeaters, comparators, daylight detectors
            if (block instanceof DoorBlock
                    || block instanceof TrapDoorBlock
                    || block instanceof FenceGateBlock
                    || block instanceof ButtonBlock
                    || block instanceof LeverBlock
                    || block instanceof NoteBlock
                    || block instanceof DiodeBlock
                    || block instanceof DaylightDetectorBlock
                    || block instanceof RedStoneWireBlock) {
                cir.setReturnValue(true);
                return;
            }

            // 2d. Interactive objects (beds, respawn anchors, cake, composter, bell, candle, flower pot, etc.)
            if (block instanceof BedBlock
                    || block instanceof RespawnAnchorBlock
                    || block instanceof CakeBlock
                    || block instanceof CandleCakeBlock
                    || block instanceof CandleBlock
                    || block instanceof ComposterBlock
                    || block instanceof BellBlock
                    || block instanceof FlowerPotBlock
                    || block instanceof JukeboxBlock
                    || block instanceof LecternBlock
                    || block instanceof CrafterBlock
                    || block instanceof ChiseledBookShelfBlock
                    || block instanceof SweetBerryBushBlock
                    || block instanceof CaveVinesBlock) {
                cir.setReturnValue(true);
                return;
            }

            // 2e. Mainhand tool actions on blocks
            ItemStack mainHand = player.getMainHandItem();
            if (mainHand.getItem() instanceof AxeItem && state.is(BlockTags.LOGS)) {
                cir.setReturnValue(true);
                return;
            }
            if (mainHand.getItem() instanceof ShovelItem && (state.is(BlockTags.DIRT) || state.is(Blocks.GRASS_BLOCK))) {
                cir.setReturnValue(true);
                return;
            }
            if (mainHand.getItem() instanceof HoeItem && (state.is(BlockTags.DIRT) || state.is(Blocks.GRASS_BLOCK))) {
                cir.setReturnValue(true);
                return;
            }

            // 2f. Offhand item interaction on blocks (e.g. placing blocks, torches, using flint & steel, bone meal, etc.)
            ItemStack offhand = player.getOffhandItem();
            if (!offhand.isEmpty()) {
                Item offItem = offhand.getItem();
                if (offItem instanceof BlockItem
                        || offItem instanceof FlintAndSteelItem
                        || offItem instanceof ShearsItem
                        || offItem instanceof BucketItem
                        || offItem instanceof BoneMealItem
                        || offItem instanceof LeadItem
                        || offItem instanceof NameTagItem) {
                    cir.setReturnValue(true);
                    return;
                }
            }
        }

        cir.setReturnValue(false);
    }
}
