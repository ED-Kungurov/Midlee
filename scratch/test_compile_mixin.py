import subprocess
import os

cp = ';'.join([
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/org/spongepowered/mixin/0.8.5/mixin-0.8.5.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-srg.jar',
    'mods/hackersandslashers-1.1.4-beta-6.1.jar'
])

src = """package com.parrypriorityfix.mixin;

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
import net.minecraft.world.item.HoeItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.ShovelItem;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.DoorBlock;
import net.minecraft.world.level.block.TrapDoorBlock;
import net.minecraft.world.level.block.FenceGateBlock;
import net.minecraft.world.level.block.ButtonBlock;
import net.minecraft.world.level.block.LeverBlock;
import net.minecraft.world.level.block.NoteBlock;
import net.minecraft.world.level.block.DiodeBlock;
import net.minecraft.world.level.block.DaylightDetectorBlock;
import net.minecraft.world.level.block.BedBlock;
import net.minecraft.world.level.block.RespawnAnchorBlock;
import net.minecraft.world.level.block.CakeBlock;
import net.minecraft.world.level.block.CandleCakeBlock;
import net.minecraft.world.level.block.CandleBlock;
import net.minecraft.world.level.block.ComposterBlock;
import net.minecraft.world.level.block.BellBlock;
import net.minecraft.world.level.block.FlowerPotBlock;
import net.minecraft.world.level.block.JukeboxBlock;
import net.minecraft.world.level.block.LecternBlock;
import net.minecraft.world.level.block.CrafterBlock;
import net.minecraft.world.level.block.ChiseledBookShelfBlock;
import net.minecraft.world.level.block.SweetBerryBushBlock;
import net.minecraft.world.level.block.CaveVinesBlock;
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

        if (hitResult.getType() == HitResult.Type.ENTITY && hitResult instanceof EntityHitResult entityHit) {
            Entity target = entityHit.getEntity();
            if (target != null && target.isAlive()) {
                if (!(target instanceof Enemy)) {
                    cir.setReturnValue(true);
                    return;
                }
            }
        }

        if (hitResult.getType() == HitResult.Type.BLOCK && hitResult instanceof BlockHitResult blockHit) {
            BlockPos pos = blockHit.getBlockPos();
            BlockState state = level.getBlockState(pos);
            Block block = state.getBlock();

            // 1. Block Entity (containers, crafting machines, modded workstations, etc.)
            if (level.getBlockEntity(pos) != null) {
                cir.setReturnValue(true);
                return;
            }

            // 2. MenuProvider (Crafting table, anvil, stonecutter, smithing table, loom, etc.)
            if (state.getMenuProvider(level, pos) != null) {
                cir.setReturnValue(true);
                return;
            }

            // 3. Doors, trapdoors, fence gates, levers, buttons, repeaters, comparators, daylight detectors
            if (block instanceof DoorBlock
                    || block instanceof TrapDoorBlock
                    || block instanceof FenceGateBlock
                    || block instanceof ButtonBlock
                    || block instanceof LeverBlock
                    || block instanceof NoteBlock
                    || block instanceof DiodeBlock
                    || block instanceof DaylightDetectorBlock) {
                cir.setReturnValue(true);
                return;
            }

            // 4. Interactive objects (beds, cake, composter, bell, candle, flower pot, jukebox, lectern, crafter, etc.)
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

            // 5. Mainhand tool actions on blocks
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

            // 6. Offhand block placement or usage
            ItemStack offhand = player.getOffhandItem();
            if (!offhand.isEmpty()) {
                if (offhand.getItem() instanceof BlockItem) {
                    cir.setReturnValue(true);
                    return;
                }
            }
        }

        cir.setReturnValue(false);
    }
}
"""

os.makedirs('scratch/src/com/parrypriorityfix/mixin', exist_ok=True)
os.makedirs('scratch/bin', exist_ok=True)
java_file = 'scratch/src/com/parrypriorityfix/mixin/PlayerHelperMixin.java'
with open(java_file, 'w', encoding='utf-8') as f:
    f.write(src)

cmd = ['javac', '-proc:none', '-cp', cp, '-d', 'scratch/bin', java_file]
res = subprocess.run(cmd, capture_output=True, text=True)
print('Exit code:', res.returncode)
print('STDOUT:', res.stdout)
print('STDERR:', res.stderr)
