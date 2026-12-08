package test;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;
import net.dndats.hackersandslashers.utils.helper.PlayerHelper;
import net.minecraft.world.entity.player.Player;

@Mixin(PlayerHelper.class)
public class TestMixin {
    @Inject(method = "isPointingAtInteractable", at = @At("HEAD"), cancellable = true)
    private static void onIsPointingAtInteractable(Player player, CallbackInfoReturnable<Boolean> cir) {
        cir.setReturnValue(true);
    }
}
