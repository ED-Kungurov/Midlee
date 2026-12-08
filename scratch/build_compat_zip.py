import json, zipfile, os

targets = [
    'right_arm.rx', 'left_arm.rx',
    'right_arm.ry', 'left_arm.ry',
    'right_arm.rz', 'left_arm.rz',
    'right_arm.tx', 'left_arm.tx',
    'right_arm.ty', 'left_arm.ty',
    'right_arm.tz', 'left_arm.tz'
]

gun_regex = "is_first_person_hand && is_holding_item_right && nbt(SelectedItem.id, raw:iregex:.*(flintlock|musket|arquebus|blunderbuss|revolver|six_shooter|hand_cannon|clockwork_rifle).*)"

def process_jem(data):
    anims = data['models'][6]['animations']
    anim_block = anims[2]
    new_anim_block = {"varb.holding_gun": gun_regex}
    for k in targets:
        val = anim_block[k]
        prefix = 'if(is_first_person_hand,'
        assert val.startswith(prefix)
        comma_pos = val.find(',', len(prefix))
        fp_val = val[len(prefix):comma_pos]
        rest = val[comma_pos+1:]
        new_val = f"if(is_first_person_hand,if(varb.holding_gun,0,{fp_val}),{rest}"
        new_anim_block[k] = new_val
    anims[2] = new_anim_block
    return data

with zipfile.ZipFile('resourcepacks/FA+Player-v1.1.zip') as z:
    player_data = json.loads(z.read('assets/minecraft/emf/cem/player.jem'))
    player_slim_data = json.loads(z.read('assets/minecraft/emf/cem/player_slim.jem'))

mod_player = process_jem(player_data)
mod_player_slim = process_jem(player_slim_data)

# Write to resourcepacks/FA_Player_Guns_Compat
os.makedirs('resourcepacks/FA_Player_Guns_Compat/assets/minecraft/emf/cem', exist_ok=True)
with open('resourcepacks/FA_Player_Guns_Compat/assets/minecraft/emf/cem/player.jem', 'w', encoding='utf-8') as f:
    json.dump(mod_player, f, separators=(',', ':'))

with open('resourcepacks/FA_Player_Guns_Compat/assets/minecraft/emf/cem/player_slim.jem', 'w', encoding='utf-8') as f:
    json.dump(mod_player_slim, f, separators=(',', ':'))

# Create zip file resourcepacks/FA_Player_Guns_Compat.zip
zip_path = 'resourcepacks/FA_Player_Guns_Compat.zip'
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
    z.write('resourcepacks/FA_Player_Guns_Compat/pack.mcmeta', 'pack.mcmeta')
    z.write('resourcepacks/FA_Player_Guns_Compat/assets/minecraft/emf/cem/player.jem', 'assets/minecraft/emf/cem/player.jem')
    z.write('resourcepacks/FA_Player_Guns_Compat/assets/minecraft/emf/cem/player_slim.jem', 'assets/minecraft/emf/cem/player_slim.jem')

print('ZIP successfully created at:', zip_path)
print('ZIP size:', os.path.getsize(zip_path))

with zipfile.ZipFile(zip_path, 'r') as z:
    print('ZIP contents:', z.namelist())
