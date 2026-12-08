import subprocess
import os

cp = ';'.join([
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/org/spongepowered/mixin/0.8.5/mixin-0.8.5.jar',
    'c:/Users/1/AppData/Roaming/Hearth/meta/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-srg.jar',
    'mods/hackersandslashers-1.1.4-beta-6.1.jar'
])

src = """package test;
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
"""

os.makedirs('scratch/test', exist_ok=True)
os.makedirs('scratch/bin', exist_ok=True)
with open('scratch/test/TestMixin.java', 'w', encoding='utf-8') as f:
    f.write(src)

cmd = ['javac', '-proc:none', '-cp', cp, '-d', 'scratch/bin', 'scratch/test/TestMixin.java']
res = subprocess.run(cmd, capture_output=True, text=True)
print('Exit code:', res.returncode)
print('STDOUT:', res.stdout)
print('STDERR:', res.stderr)
