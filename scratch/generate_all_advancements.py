import os
import json
import zipfile

BASE_DIR = 'kubejs/data'

def ensure_dir(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

def write_json(path, data):
    ensure_dir(path)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Wrote: {path}")

# ==========================================
# 1. IRONS ARTIFICE
# ==========================================
ia_disabled = [
    'dont_bring_a_gun_to_a_knife_fight',
    'fan_the_hammer',
    'fistful_of_lead',
    'mag_fed',
    'over_over_overkill',
    'pistols_at_dawn',
    'professionals_have_standards',
    'seven_sockets',
    'the_whole_arsenal',
    'ultrakill'
]

for adv in ia_disabled:
    path = os.path.join(BASE_DIR, 'irons_artifice', 'advancement', f'{adv}.json')
    write_json(path, {
        "criteria": {
            "impossible": {
                "trigger": "minecraft:impossible"
            }
        }
    })

# ==========================================
# 2. MOWZIES MOBS & BLOCK FACTORYS BOSSES
# ==========================================
# MM Root: new icon mowziesmobs:sol_visage
mm_jar = 'mods/mowziesmobs-1.21.1-1.8.2.jar'
with zipfile.ZipFile(mm_jar) as z:
    root_data = json.loads(z.read('data/mowziesmobs/advancement/root.json').decode('utf-8'))
    root_data['display']['icon'] = {
        "count": 1,
        "id": "mowziesmobs:sol_visage"
    }
    write_json(os.path.join(BASE_DIR, 'mowziesmobs', 'advancement', 'root.json'), root_data)

    # MM kill_ferrous_wroughtnaut: icon mowziesmobs:wrought_axe
    wrought_data = json.loads(z.read('data/mowziesmobs/advancement/kill_ferrous_wroughtnaut.json').decode('utf-8'))
    wrought_data['display']['icon'] = {
        "count": 1,
        "id": "mowziesmobs:wrought_axe"
    }
    write_json(os.path.join(BASE_DIR, 'mowziesmobs', 'advancement', 'kill_ferrous_wroughtnaut.json'), wrought_data)

    # MM kill_frostmaw: icon minecraft:blue_ice
    frost_data = json.loads(z.read('data/mowziesmobs/advancement/kill_frostmaw.json').decode('utf-8'))
    frost_data['display']['icon'] = {
        "count": 1,
        "id": "minecraft:blue_ice"
    }
    write_json(os.path.join(BASE_DIR, 'mowziesmobs', 'advancement', 'kill_frostmaw.json'), frost_data)

# MM disabled
mm_disabled = [
    'sculptor_challenge',
    'sculptor_failure',
    'steal_ice_crystal',
    'suns_blessing'
]
for adv in mm_disabled:
    path = os.path.join(BASE_DIR, 'mowziesmobs', 'advancement', f'{adv}.json')
    write_json(path, {
        "criteria": {
            "impossible": {
                "trigger": "minecraft:impossible"
            }
        }
    })

# BFB die_boss reparented to mowziesmobs:root
bfb_jar = 'mods/block_factorys_bosses-2.1.2-neo-1.21.1.jar'
with zipfile.ZipFile(bfb_jar) as z:
    die_boss = json.loads(z.read('data/block_factorys_bosses/advancement/die_boss.json').decode('utf-8'))
    die_boss['parent'] = 'mowziesmobs:root'
    if 'background' in die_boss['display']:
        del die_boss['display']['background']
    write_json(os.path.join(BASE_DIR, 'block_factorys_bosses', 'advancement', 'die_boss.json'), die_boss)

# ==========================================
# 3. OVERGEARED
# ==========================================
og_jar = 'mods/overgeared-neoforge-1.21.1-1.6.20.jar'
with zipfile.ZipFile(og_jar) as z:
    master_forging = json.loads(z.read('data/overgeared/advancement/master_forging.json').decode('utf-8'))
    master_forging['display']['icon'] = {
        "count": 1,
        "id": "overgeared:steel_pickaxe"
    }
    write_json(os.path.join(BASE_DIR, 'overgeared', 'advancement', 'master_forging.json'), master_forging)

# ==========================================
# 4. MINECRAFT (Story / Nether / Husbandry / Adventure)
# ==========================================
# story/obtain_armor.json: icon knightsheraldry:plate_cuirass
armor_candidates = [
    "knightsheraldry:gambeson",
    "knightsheraldry:hauberk",
    "knightsheraldry:brigandine",
    "knightsheraldry:plate_cuirass",
    "knightsheraldry:maximillian_cuirass",
    "knightsheraldry:dark_plate_cuirass",
    "knightsheraldry:golden_plate_cuirass",
    "knightsheraldry:dark_brigandine",
    "knightsheraldry:golden_brigandine",
    "knightsheraldry:xiiii_plate_breastplate",
    "knightsheraldry:dark_xiiii_plate_breastplate",
    "knightsheraldry:golden_xiiii_plate_breastplate"
]

obtain_armor_criteria = {}
requirements = []
for item in armor_candidates:
    crit_name = item.replace(':', '_')
    obtain_armor_criteria[crit_name] = {
        "trigger": "minecraft:inventory_changed",
        "conditions": {
            "items": [
                {
                    "items": item
                }
            ]
        }
    }
    requirements.append(crit_name)

obtain_armor_data = {
    "parent": "minecraft:story/smelt_iron",
    "display": {
        "icon": {
            "count": 1,
            "id": "knightsheraldry:plate_cuirass"
        },
        "title": {
            "translate": "advancements.story.obtain_armor.title"
        },
        "description": {
            "translate": "advancements.story.obtain_armor.description"
        }
    },
    "criteria": obtain_armor_criteria,
    "requirements": [
        requirements
    ],
    "sends_telemetry_event": True
}
write_json(os.path.join(BASE_DIR, 'minecraft', 'advancement', 'story', 'obtain_armor.json'), obtain_armor_data)

mc_jar = r'c:\Users\1\AppData\Roaming\Hearth\meta\libraries\net\minecraft\client\1.21.1-20240808.144430\client-1.21.1-20240808.144430-extra.jar'
with zipfile.ZipFile(mc_jar) as z:
    # story/deflect_arrow.json: update icon to magistuarmory:roundshield
    deflect_data = json.loads(z.read('data/minecraft/advancement/story/deflect_arrow.json').decode('utf-8'))
    deflect_data['display']['icon'] = {
        "count": 1,
        "id": "magistuarmory:roundshield"
    }
    write_json(os.path.join(BASE_DIR, 'minecraft', 'advancement', 'story', 'deflect_arrow.json'), deflect_data)

    # adventure/adventuring_time.json: update icon to minecraft:spyglass
    adv_time = json.loads(z.read('data/minecraft/advancement/adventure/adventuring_time.json').decode('utf-8'))
    adv_time['display']['icon'] = {
        "count": 1,
        "id": "minecraft:spyglass"
    }
    write_json(os.path.join(BASE_DIR, 'minecraft', 'advancement', 'adventure', 'adventuring_time.json'), adv_time)

    # adventure/kill_all_mobs.json: update icon to minecraft:iron_sword
    kam = json.loads(z.read('data/minecraft/advancement/adventure/kill_all_mobs.json').decode('utf-8'))
    kam['display']['icon'] = {
        "count": 1,
        "id": "minecraft:iron_sword"
    }
    write_json(os.path.join(BASE_DIR, 'minecraft', 'advancement', 'adventure', 'kill_all_mobs.json'), kam)

    # nether/explore_nether.json: update icon to minecraft:warped_fungus_on_a_stick
    en = json.loads(z.read('data/minecraft/advancement/nether/explore_nether.json').decode('utf-8'))
    en['display']['icon'] = {
        "count": 1,
        "id": "minecraft:warped_fungus_on_a_stick"
    }
    write_json(os.path.join(BASE_DIR, 'minecraft', 'advancement', 'nether', 'explore_nether.json'), en)

    # adventure/walk_on_powder_snow_with_leather_boots.json: update icon & criteria
    snow_boots = json.loads(z.read('data/minecraft/advancement/adventure/walk_on_powder_snow_with_leather_boots.json').decode('utf-8'))
    snow_boots['display']['icon'] = {
        "count": 1,
        "id": "knightsheraldry:gambeson_boots"
    }
    try:
        snow_boots['criteria']['walk_on_powder_snow_with_leather_boots']['conditions']['player'][0]['predicate']['equipment']['feet']['items'] = 'knightsheraldry:gambeson_boots'
    except Exception:
        pass
    write_json(os.path.join(BASE_DIR, 'minecraft', 'advancement', 'adventure', 'walk_on_powder_snow_with_leather_boots.json'), snow_boots)

# Disable impossible vanilla armors/tools
mc_disabled = [
    ('story', 'shiny_gear'),
    ('nether', 'netherite_armor'),
    ('husbandry', 'obtain_netherite_hoe')
]
for sub, name in mc_disabled:
    path = os.path.join(BASE_DIR, 'minecraft', 'advancement', sub, f'{name}.json')
    write_json(path, {
        "criteria": {
            "impossible": {
                "trigger": "minecraft:impossible"
            }
        }
    })

# ==========================================
# 5. CREATE
# ==========================================
create_reparent = {
    'encased_fan': 'create:andesite_casing',
    'lava_wheel_00000': 'create:water_wheel',
    'stressometer': 'create:shifting_gears',
    'stressometer_maxed': 'create:stressometer',
    'hand_crank_000': 'create:andesite_alloy',
    'mechanical_mixer': 'create:andesite_casing',
    'chute': 'create:andesite_casing',
    'burner': 'create:andesite_alloy',
    'brass': 'create:burner'
}

create_jar = 'mods/create-1.21.1-6.0.10.jar'
with zipfile.ZipFile(create_jar) as z:
    for name, new_parent in create_reparent.items():
        data = json.loads(z.read(f'data/create/advancement/{name}.json').decode('utf-8'))
        data['parent'] = new_parent
        write_json(os.path.join(BASE_DIR, 'create', 'advancement', f'{name}.json'), data)

create_disabled = [
    'anvil_plough',
    'arm_blaze_burner',
    'arm_many_targets',
    'backtank',
    'belt',
    'belt_funnel_kiss',
    'cardboard_armor',
    'cardboard_armor_trim',
    'cart_pickup',
    'chained_drain',
    'chocolate_bucket',
    'clockwork_bearing',
    'compacting',
    'conductor',
    'contraption_actors',
    'crafter_lazy_000',
    'cross_streams',
    'crusher_maxed_0000',
    'crushing_wheel',
    'cuckoo_clock',
    'deployer',
    'display_board_0',
    'display_link',
    'diving_suit',
    'diving_suit_lava',
    'drain',
    'ejector_maxed',
    'extendo_grip',
    'extendo_grip_dual',
    'factory_gauge',
    'fist_bump',
    'foods',
    'frogport',
    'funnel',
    'glass_pipe',
    'honey_drain',
    'hose_pulley',
    'hose_pulley_lava',
    'linked_controller',
    'long_train',
    'long_travel',
    'mechanical_arm',
    'mechanical_crafter',
    'mechanical_press',
    'mechanical_pump_0',
    'musical_arm',
    'package_chute_throw',
    'packager',
    'pipe_organ',
    'portable_storage_interface',
    'potato_cannon',
    'potato_cannon_collide',
    'precision_mechanism',
    'pulley_maxed',
    'red_signal',
    'saw_processing',
    'self_deploying',
    'speed_controller',
    'spout',
    'steam_engine',
    'steam_engine_maxed',
    'steam_whistle',
    'stock_ticker',
    'sturdy_sheet',
    'super_glue',
    'table_cloth_shop',
    'track_0',
    'track_crafting_factory',
    'track_signal',
    'train',
    'train_casing_00',
    'train_crash',
    'train_crash_backwards',
    'train_portal',
    'train_roadkill',
    'train_whistle',
    'water_supply',
    'wrench_goggles'
]

for adv in create_disabled:
    path = os.path.join(BASE_DIR, 'create', 'advancement', f'{adv}.json')
    write_json(path, {
        "criteria": {
            "impossible": {
                "trigger": "minecraft:impossible"
            }
        }
    })

print("\nAll advancement adjustments generated successfully!")
