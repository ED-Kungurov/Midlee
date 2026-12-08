import os
import json

def ensure_dir(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

def write_json(path, data):
    ensure_dir(path)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Wrote: {path}")

# =========================================================================
# 1. GOLDEN APPLE COW SPAWN REDUCTION
# =========================================================================
golden_cow_biome_modifier = {
  "type": "neoforge:add_spawns",
  "biomes": "#apple_cows:golden_apple_cow_spawn_biomes",
  "spawners": [
    {
      "type": "apple_cows:golden_apple_cow",
      "weight": 1,
      "minCount": 1,
      "maxCount": 1
    }
  ]
}
write_json('kubejs/data/apple_cows/neoforge/biome_modifier/golden_apple_cow_spawns.json', golden_cow_biome_modifier)

# =========================================================================
# 2. CRIMSITE VEIN WORLDGEN
# =========================================================================
crimsite_configured = {
  "type": "minecraft:ore",
  "config": {
    "discard_chance_on_air_exposure": 0.0,
    "size": 48,
    "targets": [
      {
        "state": {
          "Name": "create:crimsite"
        },
        "target": {
          "predicate_type": "minecraft:tag_match",
          "tag": "minecraft:stone_ore_replaceables"
        }
      },
      {
        "state": {
          "Name": "create:crimsite"
        },
        "target": {
          "predicate_type": "minecraft:tag_match",
          "tag": "minecraft:deepslate_ore_replaceables"
        }
      }
    ]
  }
}
write_json('kubejs/data/kubejs/worldgen/configured_feature/crimsite_ore.json', crimsite_configured)

crimsite_placed = {
  "feature": "kubejs:crimsite_ore",
  "placement": [
    {
      "type": "minecraft:rarity_filter",
      "chance": 4
    },
    {
      "type": "minecraft:in_square"
    },
    {
      "type": "minecraft:height_range",
      "height": {
        "type": "minecraft:uniform",
        "max_inclusive": {
          "absolute": 70
        },
        "min_inclusive": {
          "absolute": -30
        }
      }
    },
    {
      "type": "minecraft:biome"
    }
  ]
}
write_json('kubejs/data/kubejs/worldgen/placed_feature/crimsite_ore.json', crimsite_placed)

crimsite_bm = {
  "type": "neoforge:add_features",
  "biomes": "#minecraft:is_overworld",
  "features": "kubejs:crimsite_ore",
  "step": "underground_ores"
}
write_json('kubejs/data/kubejs/neoforge/biome_modifier/add_crimsite_ore.json', crimsite_bm)

# =========================================================================
# 3. RESTORE COPPER ORE TO WORLDGEN
# =========================================================================
copper_large = {
  "type": "minecraft:ore",
  "config": {
    "discard_chance_on_air_exposure": 0.0,
    "size": 20,
    "targets": [
      {
        "state": {
          "Name": "minecraft:copper_ore"
        },
        "target": {
          "predicate_type": "minecraft:tag_match",
          "tag": "minecraft:stone_ore_replaceables"
        }
      },
      {
        "state": {
          "Name": "minecraft:deepslate_copper_ore"
        },
        "target": {
          "predicate_type": "minecraft:tag_match",
          "tag": "minecraft:deepslate_ore_replaceables"
        }
      }
    ]
  }
}
write_json('kubejs/data/minecraft/worldgen/configured_feature/ore_copper_large.json', copper_large)

copper_small = {
  "type": "minecraft:ore",
  "config": {
    "discard_chance_on_air_exposure": 0.0,
    "size": 10,
    "targets": [
      {
        "state": {
          "Name": "minecraft:copper_ore"
        },
        "target": {
          "predicate_type": "minecraft:tag_match",
          "tag": "minecraft:stone_ore_replaceables"
        }
      },
      {
        "state": {
          "Name": "minecraft:deepslate_copper_ore"
        },
        "target": {
          "predicate_type": "minecraft:tag_match",
          "tag": "minecraft:deepslate_ore_replaceables"
        }
      }
    ]
  }
}
write_json('kubejs/data/minecraft/worldgen/configured_feature/ore_copper_small.json', copper_small)

# =========================================================================
# 4. MCA DATAPACK RECIPES & GIFTS
# =========================================================================
civil_reg = {
  "type": "minecraft:crafting_shaped",
  "pattern": [
    "EWR",
    "   ",
    "   "
  ],
  "key": {
    "W": [
      {
        "item": "minecraft:writable_book"
      }
    ],
    "E": [
      {
        "item": "minecraft:emerald"
      }
    ],
    "R": [
      {
        "item": "create:brass_ingot"
      }
    ]
  },
  "result": {
    "id": "mca:civil_registry"
  }
}
write_json('kubejs/data/mca/recipe/civil_registry.json', civil_reg)

villager_track = {
  "type": "minecraft:crafting_shaped",
  "pattern": [
    "RER",
    "RCR",
    "RRR"
  ],
  "key": {
    "C": [
      {
        "item": "minecraft:compass"
      }
    ],
    "E": [
      {
        "item": "minecraft:ender_eye"
      }
    ],
    "R": [
      {
        "item": "create:brass_ingot"
      }
    ]
  },
  "result": {
    "id": "mca:villager_tracker"
  }
}
write_json('kubejs/data/mca/recipe/villager_tracker.json', villager_track)

# Gifts
rich_blocks = {
  "conditions": [
    {
      "personality": "Greedy",
      "satisfaction_boost": 15
    }
  ],
  "items": {
    "minecraft:netherite_block": 100,
    "minecraft:diamond_block": 80,
    "minecraft:emerald_block": 60,
    "minecraft:gold_block": 60,
    "minecraft:iron_block": 40,
    "minecraft:lapis_block": 40,
    "minecraft:waxed_cut_copper": 30,
    "minecraft:waxed_cut_copper_stairs": 30,
    "minecraft:waxed_cut_copper_slab": 30,
    "minecraft:cut_copper": 25,
    "minecraft:cut_copper_stairs": 25,
    "minecraft:cut_copper_slab": 25,
    "minecraft:waxed_copper_block": 20,
    "minecraft:copper_block": 15,
    "minecraft:waxed_exposed_cut_copper": 30,
    "minecraft:waxed_exposed_cut_copper_stairs": 30,
    "minecraft:waxed_exposed_cut_copper_slab": 30,
    "minecraft:exposed_cut_copper": 25,
    "minecraft:exposed_copper_stairs": 25,
    "minecraft:exposed_copper_slab": 25,
    "minecraft:waxed_exposed_copper": 20,
    "minecraft:exposed_copper": 15,
    "minecraft:waxed_weathered_cut_copper": 30,
    "minecraft:waxed_weathered_cut_copper_stairs": 30,
    "minecraft:waxed_weathered_cut_copper_slab": 30,
    "minecraft:weathered_cut_copper": 25,
    "minecraft:weathered_copper_stairs": 25,
    "minecraft:weathered_copper_slab": 25,
    "minecraft:waxed_weathered_copper": 20,
    "minecraft:weathered_copper": 15,
    "minecraft:waxed_oxidized_cut_copper": 30,
    "minecraft:waxed_oxidized_cut_copper_stairs": 30,
    "minecraft:waxed_oxidized_cut_copper_slab": 30,
    "minecraft:oxidized_cut_copper": 25,
    "minecraft:oxidized_copper_stairs": 25,
    "minecraft:oxidized_copper_slab": 25,
    "minecraft:waxed_oxidized_copper": 20,
    "minecraft:oxidized_copper": 15,
    "minecraft:amethyst_block": 30,
    "minecraft:amethyst_cluster": 20,
    "minecraft:coal_block": 10
  }
}
write_json('kubejs/data/mca/gifts/rich_blocks.json', rich_blocks)

rich_ores = {
  "conditions": [
    {
      "personality": "Greedy",
      "satisfaction_boost": 15
    }
  ],
  "items": {
    "minecraft:netherite_ingot": 30,
    "minecraft:diamond": 25,
    "minecraft:emerald": 20,
    "minecraft:gold_ingot": 25,
    "minecraft:iron_ingot": 15,
    "minecraft:lapis_lazuli": 10,
    "minecraft:amethyst_shard": 15,
    "minecraft:copper_ingot": 5,
    "minecraft:coal": 5,
    "create:brass_ingot": 20
  }
}
write_json('kubejs/data/mca/gifts/rich_ores.json', rich_ores)

# =========================================================================
# 5. KUBEJS SCRIPTS UPDATES (REMOVED_ITEMS & replaceInput)
# =========================================================================
mca_items_to_add = [
    "    // --- MCA (Removed Items) ---",
    "    'mca:needle_and_thread',",
    "    'mca:comb',",
    "    'mca:rose_gold_dust',",
    "    'mca:rose_gold_block',",
    "    'mca:wedding_ring_rg',",
    "    'mca:engagement_ring_rg',",
    "    'mca:rose_gold_ingot',"
]
mca_items_str = "\n".join(mca_items_to_add)

# 5a. server_scripts/main.js
with open('kubejs/server_scripts/main.js', 'r', encoding='utf-8') as f:
    server_content = f.read()

if "'mca:rose_gold_ingot'" not in server_content:
    # insert before ];\n\nconst REMOVED_SET
    idx = server_content.find("];\n\nconst REMOVED_SET")
    if idx == -1:
        idx = server_content.find("];\r\n\r\nconst REMOVED_SET")
    
    if idx != -1:
        server_content = server_content[:idx] + mca_items_str + "\n" + server_content[idx:]
        print("Inserted MCA removed items into server_scripts/main.js")
    else:
        print("ERROR: Could not find insertion point in server_scripts/main.js")

# In ServerEvents.recipes, add replaceInput and recipes
recipe_hook_target = "event.replaceInput({ input: 'create:copper_sheet' }, 'create:copper_sheet', 'overgeared:copper_plate');"
if recipe_hook_target in server_content and "mca:rose_gold_ingot" not in server_content[server_content.find(recipe_hook_target):server_content.find(recipe_hook_target)+1000]:
    replacement_code = (
        "    // Replace MCA Rose Gold Ingot with Create Brass Ingot in recipes\n"
        "    event.replaceInput({ input: 'mca:rose_gold_ingot' }, 'mca:rose_gold_ingot', 'create:brass_ingot');\n"
        "    event.replaceInput({}, 'mca:rose_gold_ingot', 'create:brass_ingot');\n\n    "
        + recipe_hook_target
    )
    server_content = server_content.replace(recipe_hook_target, replacement_code, 1)
    print("Added replaceInput for rose_gold_ingot in server_scripts/main.js")

with open('kubejs/server_scripts/main.js', 'w', encoding='utf-8') as f:
    f.write(server_content)

# 5b. client_scripts/main.js
with open('kubejs/client_scripts/main.js', 'r', encoding='utf-8') as f:
    client_content = f.read()

if "'mca:rose_gold_ingot'" not in client_content:
    idx = client_content.find("];\n\nconst REMOVED_SET")
    if idx == -1:
        idx = client_content.find("];\r\n\r\nconst REMOVED_SET")
    
    if idx != -1:
        # check if last item before ]; needs a comma
        before = client_content[:idx].rstrip()
        if not before.endswith(','):
            client_content = before + ",\n" + mca_items_str + "\n" + client_content[idx:]
        else:
            client_content = client_content[:idx] + mca_items_str + "\n" + client_content[idx:]
        print("Inserted MCA removed items into client_scripts/main.js")

with open('kubejs/client_scripts/main.js', 'w', encoding='utf-8') as f:
    f.write(client_content)

# 5c. startup_scripts/main.js
with open('kubejs/startup_scripts/main.js', 'r', encoding='utf-8') as f:
    startup_content = f.read()

if "'mca:rose_gold_ingot'" not in startup_content:
    idx = startup_content.find("];\n\nREMOVED_ITEMS.forEach")
    if idx == -1:
        idx = startup_content.find("];\r\n\r\nREMOVED_ITEMS.forEach")
    if idx == -1:
        idx = startup_content.find("];\nREMOVED_ITEMS.forEach")
    if idx == -1:
        idx = startup_content.find("];\r\nREMOVED_ITEMS.forEach")
    
    if idx != -1:
        startup_content = startup_content[:idx] + mca_items_str + "\n" + startup_content[idx:]
        print("Inserted MCA removed items into startup_scripts/main.js")
    else:
        print("ERROR: Could not find insertion point in startup_scripts/main.js")

with open('kubejs/startup_scripts/main.js', 'w', encoding='utf-8') as f:
    f.write(startup_content)

print("\nAll new requests applied successfully!")

