import json, zipfile, os

with open('scratch/fa_player.jem', 'r', encoding='utf-8') as f:
    fa_data = json.load(f)

# Find the animation model in FA
fa_anims = fa_data['models'][6]['animations']

gun_regex = "is_first_person_hand && is_holding_item_right && nbt(SelectedItem.id, raw:iregex:.*(flintlock|musket|arquebus|blunderbuss|revolver|six_shooter|hand_cannon|clockwork_rifle).*)"

# Let's inspect fa_anims[2]
anim_block = fa_anims[2]
print('Original anim_block keys:', list(anim_block.keys()))

# Update anim_block
anim_block['varb.holding_gun'] = gun_regex

targets = [
    'right_arm.rx', 'left_arm.rx',
    'right_arm.ry', 'left_arm.ry',
    'right_arm.rz', 'left_arm.rz',
    'right_arm.tx', 'left_arm.tx',
    'right_arm.ty', 'left_arm.ty',
    'right_arm.tz', 'left_arm.tz'
]

for k in targets:
    val = anim_block[k]
    # In FA: if(is_first_person_hand, <fp_val>, <rest>
    # We want: if(is_first_person_hand, if(varb.holding_gun, 0, <fp_val>), <rest>
    prefix = 'if(is_first_person_hand,'
    assert val.startswith(prefix), f'{k} does not start with {prefix}: {val[:30]}'
    # find comma separating fp_val and 3rd_person
    # since fp_val is simple like var.fp_rarmrx
    comma_pos = val.find(',', len(prefix))
    fp_val = val[len(prefix):comma_pos]
    rest = val[comma_pos+1:]
    new_val = f"if(is_first_person_hand,if(varb.holding_gun,0,{fp_val}),{rest}"
    anim_block[k] = new_val
    print(f'{k}: {new_val[:120]}...')

