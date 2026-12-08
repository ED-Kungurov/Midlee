import json, os, zipfile

def build_jem(base_path):
    with open(base_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # We find model with animations
    for model in data.get('models', []):
        if 'animations' in model:
            anims = model['animations']
            for anim in anims:
                if 'varb.holding_gun' in anim or 'right_arm.tx' in anim:
                    # Update holding_gun definition
                    anim['varb.holding_gun'] = "is_holding_item_right && nbt(SelectedItem.id, raw:iregex:.*(flintlock|musket|arquebus|blunderbuss|revolver|six_shooter|hand_cannon|clockwork_rifle).*)"
                    
                    # Original Fresh Animations 3rd person formulas:
                    orig_3rd = {
                        "right_arm.rx": "-var.root_rx*(if(varb.21_2_plus,1,0)-var.swim)+(var.idl_rarmrx+var.mvmnt_rarmrx+var.udrwtr_rarmrx+var.gldng_rarmrx+var.vrtcl_rarmrx+var.fly_rarmrx+var.eqp_rarmrx)*(1-var.ractionT*var.ractionT)+var.spr_rarmrx)+var.RarmRX_drag*(var.ractionT*var.ractionT)",
                        "left_arm.rx": "-var.root_rx*(if(varb.21_2_plus,1,0)-var.swim)+(var.idl_larmrx+var.mvmnt_larmrx+var.udrwtr_larmrx+var.gldng_larmrx+var.vrtcl_larmrx+var.fly_larmrx+var.eqp_larmrx)*(1-var.lactionT*var.lactionT)+var.spr_larmrx)+var.LarmRX_drag*(var.lactionT*var.lactionT)",
                        "right_arm.ry": "if(varb.21_2_plus,0,var.root_ry/3)+(var.idl_rarmry+var.mvmnt_rarmry+var.udrwtr_rarmry+var.gldng_rarmry+var.vrtcl_rarmry+var.fly_rarmry+var.eqp_rarmry)*(1-var.ractionT*var.ractionT))+var.RarmRY_drag*(var.ractionT*var.ractionT)",
                        "left_arm.ry": "if(varb.21_2_plus,0,var.root_ry/3)+(var.idl_larmry+var.mvmnt_larmry+var.udrwtr_larmry+var.gldng_larmry+var.vrtcl_larmry+var.fly_larmry+var.eqp_larmry)*(1-var.lactionT*var.lactionT))+var.LarmRY_drag*(var.lactionT*var.lactionT)",
                        "right_arm.rz": "if(varb.21_2_plus,0,var.root_rz/2)+(var.idl_rarmrz+var.mvmnt_rarmrz+var.udrwtr_rarmrz+var.gldng_rarmrz+var.vrtcl_rarmrz+var.fly_rarmrz+var.eqp_rarmrz)*(1-var.ractionT*var.ractionT))+var.RarmRZ_drag*(var.ractionT*var.ractionT)",
                        "left_arm.rz": "if(varb.21_2_plus,0,var.root_rz/2)+(var.idl_larmrz+var.mvmnt_larmrz+var.udrwtr_larmrz+var.gldng_larmrz+var.vrtcl_larmrz+var.fly_larmrz+var.eqp_larmrz)*(1-var.lactionT*var.lactionT))+var.LarmRZ_drag*(var.lactionT*var.lactionT)",
                        "right_arm.tx": "body.tx+(-cos(var.body_ry)*5+5)*(var.idle+var.ractionT+var.gliding)-5+var.idl_rarmtx+var.mvmnt_rarmtx+var.udrwtr_rarmtx+var.vrtcl_rarmtx)+(right_arm.tx+5)*(var.ractionT*var.ractionT)",
                        "left_arm.tx": "body.tx+(cos(var.body_ry)*5-5)*(var.idle+var.lactionT+var.gliding)+5+var.idl_larmtx+var.mvmnt_larmtx+var.udrwtr_larmtx+var.vrtcl_larmtx)+(left_arm.tx-5)*(var.lactionT*var.lactionT)",
                        "right_arm.ty": "body.ty+cos(var.body_rx)*2-2+2+var.idl_rarmty+var.mvmnt_rarmty+var.udrwtr_rarmty+var.vrtcl_rarmty)+(right_arm.ty-2*var.sneak2-2)*(var.ractionT*var.ractionT)",
                        "left_arm.ty": "body.ty+cos(var.body_rx)*2-2+2+var.idl_larmty+var.mvmnt_larmty+var.udrwtr_larmty+var.vrtcl_larmty)+(left_arm.ty-2*var.sneak2-2)*(var.lactionT*var.lactionT)",
                        "right_arm.tz": "body.tz+sin(var.body_rx)*2+(sin(var.body_ry)*5)*(var.idle+var.ractionT+var.gliding)+var.idl_rarmtz+var.mvmnt_rarmtz+var.udrwtr_rarmtz+var.vrtcl_rarmtz+var.fly_rarmtz+var.eqp_rarmtz)+(right_arm.tz)*(var.ractionT*var.ractionT)",
                        "left_arm.tz": "body.tz+sin(var.body_rx)*2+(-sin(var.body_ry)*5)*(var.idle+var.lactionT+var.gliding)+var.idl_larmtz+var.mvmnt_larmtz+var.udrwtr_larmtz+var.vrtcl_larmtz+var.fly_larmtz+var.eqp_larmtz)+(left_arm.tz)*(var.lactionT*var.lactionT)"
                    }
                    
                    fps = {
                        "right_arm.rx": "var.fp_rarmrx",
                        "left_arm.rx": "var.fp_larmrx",
                        "right_arm.ry": "var.fp_rarmry",
                        "left_arm.ry": "var.fp_larmry",
                        "right_arm.rz": "var.fp_rarmrz",
                        "left_arm.rz": "var.fp_larmrz",
                        "right_arm.tx": "var.fp_rarmtx",
                        "left_arm.tx": "var.fp_larmtx",
                        "right_arm.ty": "var.fp_rarmty",
                        "left_arm.ty": "var.fp_larmty",
                        "right_arm.tz": "var.fp_larmtz",
                        "left_arm.tz": "var.fp_larmtz"
                    }
                    
                    for k in orig_3rd:
                        # if is_first_person_hand, then (if holding gun: 0, else: fp_var), else: 3rd_person_formula
                        anim[k] = f"if(is_first_person_hand,if(varb.holding_gun,0,{fps[k]}),{orig_3rd[k]})"
                        
    return data

player_jem = build_jem('resourcepacks/FA_Player_Guns_Compat/assets/minecraft/emf/cem/player.jem')
player_slim_jem = build_jem('resourcepacks/FA_Player_Guns_Compat/assets/minecraft/emf/cem/player_slim.jem')

print('player.jem animations updated successfully')
print('Sample right_arm.tx:', player_jem['models'][6]['animations'][2]['right_arm.tx'])
print('Sample left_arm.tx:', player_jem['models'][6]['animations'][2]['left_arm.tx'])
