import zipfile, subprocess

jar = 'mods/stoneycore-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for cls in [
        'banduty/stoneycore/event/StaminaHudOverlay.class',
        'banduty/stoneycore/event/PlayerStaminaHandler.class',
        'banduty/stoneycore/event/PlayerTickHandler.class',
        'banduty/stoneycore/client/overlay/StoneyCoreOverlayRenderer.class',
        'banduty/stoneycore/stamina/StaminaUtil.class'
    ]:
        z.extract(cls, 'scratch')
        res = subprocess.run(['javap', '-c', '-p', f'scratch/{cls}'], capture_output=True, text=True)
        print(f"=== {cls} ===")
        for line in res.stdout.splitlines():
            if 'disableStamina' in line or 'render' in line.lower() or 'overlay' in line.lower() or 'tick' in line.lower():
                print("  ", line)

