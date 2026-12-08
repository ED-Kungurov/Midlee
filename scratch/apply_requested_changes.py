import os
import json

BASE_DIR = 'kubejs/data'

def ensure_dir(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

def write_json(path, data):
    ensure_dir(path)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Wrote: {path}")

# =========================================================================
# 1. DISABLE REMOVED BOSS ADVANCEMENTS & UPDATE KILL_ALL_BOSSES
# =========================================================================
bfb_disabled = [
    'kill_kraken',
    'no_hit_kraken',
    'kill_sandworm',
    'no_hit_sandworm',
    'kill_yeti',
    'no_hit_yeti'
]

for adv in bfb_disabled:
    path = os.path.join(BASE_DIR, 'block_factorys_bosses', 'advancement', f'{adv}.json')
    write_json(path, {
        "criteria": {
            "impossible": {
                "trigger": "minecraft:impossible"
            }
        }
    })

# Update kill_all_bosses to require only surviving bosses (Dragon & Knight)
kill_all_bosses = {
    "parent": "block_factorys_bosses:kill_boss_under_minute",
    "criteria": {
        "kill_dragon": {
            "conditions": {
                "entity": [
                    {
                        "condition": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {
                            "type": "block_factorys_bosses:infernal_dragon"
                        }
                    }
                ]
            },
            "trigger": "minecraft:player_killed_entity"
        },
        "kill_knight": {
            "conditions": {
                "entity": [
                    {
                        "condition": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {
                            "type": "block_factorys_bosses:underworld_knight"
                        }
                    }
                ]
            },
            "trigger": "minecraft:player_killed_entity"
        }
    },
    "display": {
        "description": {
            "translate": "advancement.kill_all_bosses.desc"
        },
        "frame": "challenge",
        "icon": {
            "components": {
                "minecraft:custom_model_data": 4
            },
            "count": 1,
            "id": "block_factorys_bosses:achievement_icons"
        },
        "title": {
            "translate": "advancement.kill_all_bosses.title"
        }
    },
    "requirements": [
        [
            "kill_dragon"
        ],
        [
            "kill_knight"
        ]
    ],
    "rewards": {
        "experience": 1000
    },
    "sends_telemetry_event": True
}
write_json(os.path.join(BASE_DIR, 'block_factorys_bosses', 'advancement', 'kill_all_bosses.json'), kill_all_bosses)


# =========================================================================
# 2. REMOVE STRUCTURES FROM KNIGHTS AND HERALDRY
# =========================================================================
forges = [
    'desert_craftmans_forge',
    'frozen_peaks_craftmans_forge',
    'plains_craftmans_forge',
    'savanna_craftmans_forge',
    'taiga_craftmans_forge'
]

# 2a. Override structure_set to empty structures with large separation
for forge in forges:
    structure_set_path = os.path.join(BASE_DIR, 'knightsheraldry', 'worldgen', 'structure_set', f'{forge}.json')
    write_json(structure_set_path, {
        "structures": [],
        "placement": {
            "type": "minecraft:random_spread",
            "spacing": 1000,
            "separation": 999,
            "salt": 1
        }
    })

# 2b. Override biome tags to replace with empty list
for forge in forges:
    biome_tag_path = os.path.join(BASE_DIR, 'knightsheraldry', 'tags', 'worldgen', 'biome', 'has_structure', f'{forge}.json')
    write_json(biome_tag_path, {
        "replace": True,
        "values": []
    })

print("\nSuccessfully applied all requested changes!")

