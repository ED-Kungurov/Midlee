// Server script for recipe modifications and item removals
// Profile: Midlee (Medieval Modpack)

const REMOVED_ITEMS = [
    // --- Iron's Artifice (Firearms, attachments & hats) ---
    'irons_artifice:blunderbuss',
    'irons_artifice:blackpowder_revolver',
    'irons_artifice:six_shooter',
    'irons_artifice:arquebus',
    'irons_artifice:clockwork_rifle',
    'irons_artifice:cowboy_hat',
    'irons_artifice:tricorne',
    'irons_artifice:scope_attachment_modifier',
    'irons_artifice:bayonet_attachment_modifier',
    'irons_artifice:gun_oil_modifier',

    // --- Vanilla Minecraft (Diamond Weapons & Nautilus Armor) ---
    'minecraft:diamond_sword',
    'minecraft:diamond_spear',
    'minecraft:diamond_nautilus_armor',

    // --- Caverns & Chasms / Overgeared: Copper Nuggets (replaced with minecraft:copper_nugget) ---
    'caverns_and_chasms:copper_nugget',
    'overgeared:copper_nugget',

    // --- Caverns & Chasms: Tools, Weapons & Utility ---
    'caverns_and_chasms:necromium_sword',
    'caverns_and_chasms:necromium_axe',
    'caverns_and_chasms:necromium_pickaxe',
    'caverns_and_chasms:necromium_hoe',
    'caverns_and_chasms:necromium_shovel',
    'caverns_and_chasms:copper_sword',
    'caverns_and_chasms:copper_shovel',
    'caverns_and_chasms:copper_pickaxe',
    'caverns_and_chasms:copper_axe',
    'caverns_and_chasms:copper_hoe',
    'caverns_and_chasms:exposed_copper_sword',
    'caverns_and_chasms:exposed_copper_shovel',
    'caverns_and_chasms:exposed_copper_pickaxe',
    'caverns_and_chasms:exposed_copper_axe',
    'caverns_and_chasms:exposed_copper_hoe',
    'caverns_and_chasms:weathered_copper_sword',
    'caverns_and_chasms:weathered_copper_shovel',
    'caverns_and_chasms:weathered_copper_pickaxe',
    'caverns_and_chasms:weathered_copper_axe',
    'caverns_and_chasms:weathered_copper_hoe',
    'caverns_and_chasms:oxidized_copper_sword',
    'caverns_and_chasms:oxidized_copper_shovel',
    'caverns_and_chasms:oxidized_copper_pickaxe',
    'caverns_and_chasms:oxidized_copper_axe',
    'caverns_and_chasms:oxidized_copper_hoe',
    'caverns_and_chasms:waxed_copper_sword',
    'caverns_and_chasms:waxed_copper_shovel',
    'caverns_and_chasms:waxed_copper_pickaxe',
    'caverns_and_chasms:waxed_copper_axe',
    'caverns_and_chasms:waxed_copper_hoe',
    'caverns_and_chasms:waxed_exposed_copper_sword',
    'caverns_and_chasms:waxed_exposed_copper_shovel',
    'caverns_and_chasms:waxed_exposed_copper_pickaxe',
    'caverns_and_chasms:waxed_exposed_copper_axe',
    'caverns_and_chasms:waxed_exposed_copper_hoe',
    'caverns_and_chasms:waxed_weathered_copper_sword',
    'caverns_and_chasms:waxed_weathered_copper_shovel',
    'caverns_and_chasms:waxed_weathered_copper_pickaxe',
    'caverns_and_chasms:waxed_weathered_copper_axe',
    'caverns_and_chasms:waxed_weathered_copper_hoe',
    'caverns_and_chasms:waxed_oxidized_copper_sword',
    'caverns_and_chasms:waxed_oxidized_copper_shovel',
    'caverns_and_chasms:waxed_oxidized_copper_pickaxe',
    'caverns_and_chasms:waxed_oxidized_copper_axe',
    'caverns_and_chasms:waxed_oxidized_copper_hoe',
    'caverns_and_chasms:silver_sword',
    'caverns_and_chasms:silver_shovel',
    'caverns_and_chasms:silver_pickaxe',
    'caverns_and_chasms:silver_axe',
    'caverns_and_chasms:silver_hoe',
    'caverns_and_chasms:kunai',
    'caverns_and_chasms:depth_gauge',
    'caverns_and_chasms:golden_bucket',
    'caverns_and_chasms:golden_lava_bucket',
    'caverns_and_chasms:golden_water_bucket',
    'caverns_and_chasms:golden_powder_snow_bucket',
    'caverns_and_chasms:golden_milk_bucket',
    'caverns_and_chasms:necromium_ingot',
    'caverns_and_chasms:necromium_nugget',
    'caverns_and_chasms:bejeweled_apple',

    // --- Caverns & Chasms: Armor & Horse Armor ---
    'caverns_and_chasms:copper_helmet',
    'caverns_and_chasms:copper_chestplate',
    'caverns_and_chasms:copper_leggings',
    'caverns_and_chasms:copper_boots',
    'caverns_and_chasms:exposed_copper_helmet',
    'caverns_and_chasms:exposed_copper_chestplate',
    'caverns_and_chasms:exposed_copper_leggings',
    'caverns_and_chasms:exposed_copper_boots',
    'caverns_and_chasms:weathered_copper_helmet',
    'caverns_and_chasms:weathered_copper_chestplate',
    'caverns_and_chasms:weathered_copper_leggings',
    'caverns_and_chasms:weathered_copper_boots',
    'caverns_and_chasms:oxidized_copper_helmet',
    'caverns_and_chasms:oxidized_copper_chestplate',
    'caverns_and_chasms:oxidized_copper_leggings',
    'caverns_and_chasms:oxidized_copper_boots',
    'caverns_and_chasms:waxed_copper_helmet',
    'caverns_and_chasms:waxed_copper_chestplate',
    'caverns_and_chasms:waxed_copper_leggings',
    'caverns_and_chasms:waxed_copper_boots',
    'caverns_and_chasms:waxed_exposed_copper_helmet',
    'caverns_and_chasms:waxed_exposed_copper_chestplate',
    'caverns_and_chasms:waxed_exposed_copper_leggings',
    'caverns_and_chasms:waxed_exposed_copper_boots',
    'caverns_and_chasms:waxed_weathered_copper_helmet',
    'caverns_and_chasms:waxed_weathered_copper_chestplate',
    'caverns_and_chasms:waxed_weathered_copper_leggings',
    'caverns_and_chasms:waxed_weathered_copper_boots',
    'caverns_and_chasms:waxed_oxidized_copper_helmet',
    'caverns_and_chasms:waxed_oxidized_copper_chestplate',
    'caverns_and_chasms:waxed_oxidized_copper_leggings',
    'caverns_and_chasms:waxed_oxidized_copper_boots',
    'caverns_and_chasms:copper_horse_armor',
    'caverns_and_chasms:exposed_copper_horse_armor',
    'caverns_and_chasms:weathered_copper_horse_armor',
    'caverns_and_chasms:oxidized_copper_horse_armor',
    'caverns_and_chasms:waxed_copper_horse_armor',
    'caverns_and_chasms:waxed_exposed_copper_horse_armor',
    'caverns_and_chasms:waxed_weathered_copper_horse_armor',
    'caverns_and_chasms:waxed_oxidized_copper_horse_armor',
    'caverns_and_chasms:silver_helmet',
    'caverns_and_chasms:silver_chestplate',
    'caverns_and_chasms:silver_leggings',
    'caverns_and_chasms:silver_boots',
    'caverns_and_chasms:sanguine_helmet',
    'caverns_and_chasms:sanguine_chestplate',
    'caverns_and_chasms:sanguine_leggings',
    'caverns_and_chasms:sanguine_boots',
    'caverns_and_chasms:necromium_helmet',
    'caverns_and_chasms:necromium_chestplate',
    'caverns_and_chasms:necromium_leggings',
    'caverns_and_chasms:necromium_boots',
    'caverns_and_chasms:necromium_horse_armor',
    'caverns_and_chasms:netherite_horse_armor',

    // --- Caverns & Chasms: Blocks, Doors, Toolboxes & Ducts ---
    'caverns_and_chasms:roller_door',
    'caverns_and_chasms:roller_window',
    'caverns_and_chasms:packing_container',
    'caverns_and_chasms:toolbox',
    'caverns_and_chasms:exposed_toolbox',
    'caverns_and_chasms:weathered_toolbox',
    'caverns_and_chasms:oxidized_toolbox',
    'caverns_and_chasms:waxed_toolbox',
    'caverns_and_chasms:waxed_exposed_toolbox',
    'caverns_and_chasms:waxed_weathered_toolbox',
    'caverns_and_chasms:waxed_oxidized_toolbox',
    'caverns_and_chasms:storage_duct',
    'caverns_and_chasms:storage_duct_hatch',

    // --- Caverns & Chasms: Armor Trim Templates ---
    'caverns_and_chasms:core_armor_trim_smithing_template',
    'caverns_and_chasms:forger_armor_trim_smithing_template',
    'caverns_and_chasms:immolate_armor_trim_smithing_template',
    'caverns_and_chasms:plate_armor_trim_smithing_template',
    'caverns_and_chasms:rim_armor_trim_smithing_template',
    'caverns_and_chasms:exile_armor_trim_smithing_template',
    'caverns_and_chasms:trim_modifier_smithing_template',

    // --- Caverns & Chasms: Potions & Entity Items ---
    'caverns_and_chasms:tether_potion',
    'caverns_and_chasms:copper_golem_spawn_egg',
    'caverns_and_chasms:oxidized_copper_golem',
    'caverns_and_chasms:waxed_oxidized_copper_golem',

    // --- Caverns & Chasms: Duplicate copper blocks removed in favor of VanillaBackport ---
    'caverns_and_chasms:copper_bars',
    'caverns_and_chasms:exposed_copper_bars',
    'caverns_and_chasms:weathered_copper_bars',
    'caverns_and_chasms:oxidized_copper_bars',
    'caverns_and_chasms:waxed_copper_bars',
    'caverns_and_chasms:waxed_exposed_copper_bars',
    'caverns_and_chasms:waxed_weathered_copper_bars',
    'caverns_and_chasms:waxed_oxidized_copper_bars',
    'caverns_and_chasms:copper_lantern',
    'caverns_and_chasms:exposed_copper_lantern',
    'caverns_and_chasms:weathered_copper_lantern',
    'caverns_and_chasms:oxidized_copper_lantern',
    'caverns_and_chasms:waxed_copper_lantern',
    'caverns_and_chasms:waxed_exposed_copper_lantern',
    'caverns_and_chasms:waxed_weathered_copper_lantern',
    'caverns_and_chasms:waxed_oxidized_copper_lantern',
    'caverns_and_chasms:exposed_lightning_rod',
    'caverns_and_chasms:weathered_lightning_rod',
    'caverns_and_chasms:oxidized_lightning_rod',
    'caverns_and_chasms:waxed_lightning_rod',
    'caverns_and_chasms:waxed_exposed_lightning_rod',
    'caverns_and_chasms:waxed_weathered_lightning_rod',
    'caverns_and_chasms:waxed_oxidized_lightning_rod',

    // --- Caverns & Chasms: Placed Ingot Blocks ---
    'caverns_and_chasms:copper_ingot_placed',
    'caverns_and_chasms:exposed_copper_ingot_placed',
    'caverns_and_chasms:weathered_copper_ingot_placed',
    'caverns_and_chasms:oxidized_copper_ingot_placed',
    'caverns_and_chasms:waxed_copper_ingot_placed',
    'caverns_and_chasms:waxed_exposed_copper_ingot_placed',
    'caverns_and_chasms:waxed_weathered_copper_ingot_placed',
    'caverns_and_chasms:waxed_oxidized_copper_ingot_placed',
    'caverns_and_chasms:iron_ingot_placed',
    'caverns_and_chasms:gold_ingot_placed',
    'caverns_and_chasms:netherite_ingot_placed',
    'caverns_and_chasms:silver_ingot_placed',
    'caverns_and_chasms:tin_ingot_placed',
    'caverns_and_chasms:necromium_ingot_placed',
    'caverns_and_chasms:brick_placed',
    'caverns_and_chasms:nether_brick_placed',
    'caverns_and_chasms:coal_placed',
    'caverns_and_chasms:charcoal_placed',

    // --- VanillaBackport: Copper Chains removed (keeping C&C chains) ---
    'minecraft:copper_chain',
    'minecraft:exposed_copper_chain',
    'minecraft:weathered_copper_chain',
    'minecraft:oxidized_copper_chain',
    'minecraft:waxed_copper_chain',
    'minecraft:waxed_exposed_copper_chain',
    'minecraft:waxed_weathered_copper_chain',
    'minecraft:waxed_oxidized_copper_chain',

    // --- Naturalist: Rats (in favor of C&C rats) ---
    'naturalist:rat',
    'naturalist:rat_spawn_egg',


    // --- Vanilla Minecraft (Armor: Iron, Gold, Diamond, Netherite) ---
    'minecraft:iron_helmet',
    'minecraft:iron_chestplate',
    'minecraft:iron_leggings',
    'minecraft:iron_boots',
    'minecraft:golden_helmet',
    'minecraft:golden_chestplate',
    'minecraft:golden_leggings',
    'minecraft:golden_boots',
    'minecraft:diamond_helmet',
    'minecraft:diamond_chestplate',
    'minecraft:diamond_leggings',
    'minecraft:diamond_boots',
    'minecraft:netherite_helmet',
    'minecraft:netherite_chestplate',
    'minecraft:netherite_leggings',
    'minecraft:netherite_boots',

    // --- VanillaBackport (Copper Tools & Armor) ---
    'minecraft:copper_sword',
    'minecraft:copper_axe',
    'minecraft:copper_pickaxe',
    'minecraft:copper_shovel',
    'minecraft:copper_hoe',
    'minecraft:copper_helmet',
    'minecraft:copper_chestplate',
    'minecraft:copper_leggings',
    'minecraft:copper_boots',

    // --- Create (Modern/Tech, Trains, Fluids, Sheets, etc.) ---
    'create:copper_backtank',
    'create:netherite_backtank',
    'create:linked_controller',
    'create:potato_cannon',
    'create:extendo_grip',
    'create:schematicannon',
    'create:schematic_table',
    'create:cuckoo_clock',
    'create:smart_chute',
    'create:fluid_pipe',
    'create:mechanical_pump',
    'create:smart_fluid_pipe',
    'create:fluid_valve',
    'create:copper_valve_handle',
    'create:fluid_tank',
    'create:hose_pulley',
    'create:item_drain',
    'create:spout',
    'create:portable_fluid_interface',
    'create:steam_engine',
    'create:steam_whistle',
    'create:rotation_speed_controller',
    'create:mechanical_arm',
    'create:track',
    'create:railway_casing',
    'create:schedule',
    'create:track_station',
    'create:track_signal',
    'create:track_observer',
    'create:controls',
    'create:andesite_funnel',
    'create:brass_funnel',
    'create:andesite_tunnel',
    'create:brass_tunnel',
    'create:content_observer',
    'create:stockpile_switch',
    'create:item_vault',
    'create:packager',
    'create:repackager',
    'create:package_frogport',
    'create:white_postbox',
    'create:stock_link',
    'create:stock_ticker',
    'create:redstone_requester',
    'create:factory_gauge',
    'create:display_link',
    'create:display_board',
    'create:nixie_tube',
    'create:analog_lever',
    'create:belt_connector',
    'create:copper_diving_helmet',
    'create:netherite_diving_helmet',
    'create:copper_diving_boots',
    'create:netherite_diving_boots',
    'create:cardboard_helmet',
    'create:cardboard_chestplate',
    'create:cardboard_leggings',
    'create:cardboard_boots',
    'create:cardboard_sword',
    'create:empty_schematic',
    'create:schematic_and_quill',
    'create:goggles',
    'create:precision_mechanism',
    'create:copper_sheet',
    'create:iron_sheet',
    'create:sturdy_sheet',

    // --- Icy's Better Horses ---
    'icys-better-horses:horse_stabilizer_gear',

    // --- Overgeared Epic Knights (Bronze, Silver & Tin Blades / Plates) ---
    'overgeared_epic_knights:bronze_stylet_blade',
    'overgeared_epic_knights:bronze_shortsword_blade',
    'overgeared_epic_knights:bronze_katzbalger_blade',
    'overgeared_epic_knights:bronze_pike_blade',
    'overgeared_epic_knights:bronze_ahlspiess_blade',
    'overgeared_epic_knights:bronze_lochaberaxe_blade',
    'overgeared_epic_knights:bronze_concavehalberd_blade',
    'overgeared_epic_knights:bronze_heavymace_blade',
    'overgeared_epic_knights:bronze_heavywarhammer_blade',
    'overgeared_epic_knights:bronze_lucernhammer_blade',
    'overgeared_epic_knights:bronze_morgenstern_blade',
    'overgeared_epic_knights:bronze_bastardsword_blade',
    'overgeared_epic_knights:bronze_estoc_blade',
    'overgeared_epic_knights:bronze_claymore_blade',
    'overgeared_epic_knights:bronze_zweihander_blade',
    'overgeared_epic_knights:bronze_guisarme_blade',
    'overgeared_epic_knights:bronze_plate',
    'overgeared_epic_knights:silver_plate',
    'overgeared_epic_knights:tin_plate',
    'overgeared_epic_knights:silver_stylet_blade',
    'overgeared_epic_knights:silver_shortsword_blade',
    'overgeared_epic_knights:silver_katzbalger_blade',
    'overgeared_epic_knights:silver_pike_blade',
    'overgeared_epic_knights:silver_ahlspiess_blade',
    'overgeared_epic_knights:silver_lochaberaxe_blade',
    'overgeared_epic_knights:silver_concavehalberd_blade',
    'overgeared_epic_knights:silver_heavymace_blade',
    'overgeared_epic_knights:silver_heavywarhammer_blade',
    'overgeared_epic_knights:silver_lucernhammer_blade',
    'overgeared_epic_knights:silver_morgenstern_blade',
    'overgeared_epic_knights:silver_bastardsword_blade',
    'overgeared_epic_knights:silver_estoc_blade',
    'overgeared_epic_knights:silver_claymore_blade',
    'overgeared_epic_knights:silver_zweihander_blade',
    'overgeared_epic_knights:silver_guisarme_blade',
    'overgeared_epic_knights:tin_stylet_blade',
    'overgeared_epic_knights:tin_shortsword_blade',
    'overgeared_epic_knights:tin_katzbalger_blade',
    'overgeared_epic_knights:tin_pike_blade',
    'overgeared_epic_knights:tin_ahlspiess_blade',
    'overgeared_epic_knights:tin_lochaberaxe_blade',
    'overgeared_epic_knights:tin_concavehalberd_blade',
    'overgeared_epic_knights:tin_heavymace_blade',
    'overgeared_epic_knights:tin_heavywarhammer_blade',
    'overgeared_epic_knights:tin_guisarme_blade',
    'overgeared_epic_knights:tin_zweihander_blade',
    'overgeared_epic_knights:tin_claymore_blade',
    'overgeared_epic_knights:tin_estoc_blade',
    'overgeared_epic_knights:tin_bastardsword_blade',
    'overgeared_epic_knights:tin_morgenstern_blade',
    'overgeared_epic_knights:tin_lucernhammer_blade',

    // --- Overgeared Epic Knights (Removed Cosmetics) ---
    'overgeared_epic_knights:crusader_surcoat',
    'overgeared_epic_knights:hussar_wings',

    // --- Epic Knights: Bronze Weapons & Shields ---
    'magistuarmory:bronze_ahlspiess',
    'magistuarmory:bronze_bastardsword',
    'magistuarmory:bronze_buckler',
    'magistuarmory:bronze_chainmorgenstern',
    'magistuarmory:bronze_chivalrylance',
    'magistuarmory:bronze_claymore',
    'magistuarmory:bronze_concavehalberd',
    'magistuarmory:bronze_ellipticalshield',
    'magistuarmory:bronze_estoc',
    'magistuarmory:bronze_flamebladedsword',
    'magistuarmory:bronze_guisarme',
    'magistuarmory:bronze_heatershield',
    'magistuarmory:bronze_heavymace',
    'magistuarmory:bronze_heavywarhammer',
    'magistuarmory:bronze_katzbalger',
    'magistuarmory:bronze_kiteshield',
    'magistuarmory:bronze_lochaberaxe',
    'magistuarmory:bronze_lucernhammer',
    'magistuarmory:bronze_morgenstern',
    'magistuarmory:bronze_pavese',
    'magistuarmory:bronze_pike',
    'magistuarmory:bronze_ranseur',
    'magistuarmory:bronze_rondache',
    'magistuarmory:bronze_roundshield',
    'magistuarmory:bronze_shortsword',
    'magistuarmory:bronze_stylet',
    'magistuarmory:bronze_target',
    'magistuarmory:bronze_tartsche',
    'magistuarmory:bronze_zweihander',

    // --- Epic Knights: Silver Weapons & Shields ---
    'magistuarmory:silver_ahlspiess',
    'magistuarmory:silver_bastardsword',
    'magistuarmory:silver_buckler',
    'magistuarmory:silver_chainmorgenstern',
    'magistuarmory:silver_chivalrylance',
    'magistuarmory:silver_claymore',
    'magistuarmory:silver_concavehalberd',
    'magistuarmory:silver_ellipticalshield',
    'magistuarmory:silver_estoc',
    'magistuarmory:silver_flamebladedsword',
    'magistuarmory:silver_guisarme',
    'magistuarmory:silver_heatershield',
    'magistuarmory:silver_heavymace',
    'magistuarmory:silver_heavywarhammer',
    'magistuarmory:silver_katzbalger',
    'magistuarmory:silver_kiteshield',
    'magistuarmory:silver_lochaberaxe',
    'magistuarmory:silver_lucernhammer',
    'magistuarmory:silver_morgenstern',
    'magistuarmory:silver_pavese',
    'magistuarmory:silver_pike',
    'magistuarmory:silver_ranseur',
    'magistuarmory:silver_rondache',
    'magistuarmory:silver_roundshield',
    'magistuarmory:silver_shortsword',
    'magistuarmory:silver_stylet',
    'magistuarmory:silver_target',
    'magistuarmory:silver_tartsche',
    'magistuarmory:silver_zweihander',

    // --- Epic Knights: Tin Weapons & Shields ---
    'magistuarmory:tin_ahlspiess',
    'magistuarmory:tin_bastardsword',
    'magistuarmory:tin_buckler',
    'magistuarmory:tin_chainmorgenstern',
    'magistuarmory:tin_chivalrylance',
    'magistuarmory:tin_claymore',
    'magistuarmory:tin_concavehalberd',
    'magistuarmory:tin_ellipticalshield',
    'magistuarmory:tin_estoc',
    'magistuarmory:tin_flamebladedsword',
    'magistuarmory:tin_guisarme',
    'magistuarmory:tin_heatershield',
    'magistuarmory:tin_heavymace',
    'magistuarmory:tin_heavywarhammer',
    'magistuarmory:tin_katzbalger',
    'magistuarmory:tin_kiteshield',
    'magistuarmory:tin_lochaberaxe',
    'magistuarmory:tin_lucernhammer',
    'magistuarmory:tin_morgenstern',
    'magistuarmory:tin_pavese',
    'magistuarmory:tin_pike',
    'magistuarmory:tin_ranseur',
    'magistuarmory:tin_rondache',
    'magistuarmory:tin_roundshield',
    'magistuarmory:tin_shortsword',
    'magistuarmory:tin_stylet',
    'magistuarmory:tin_target',
    'magistuarmory:tin_tartsche',
    'magistuarmory:tin_zweihander',

    // --- Epic Knights: Steel Nugget (replaced by Overgeared) ---
    'magistuarmory:steel_nugget',

    // --- Infernal Expansion ---
    'infernalexp:blindsight_tongue',
    'infernalexp:blindsight_tongue_stew',
    'infernalexp:blindsight_tongue_whip',

    // --- Iron's Artifice (Single-shot incompatible modifiers & Musket) ---
    'irons_artifice:mechanical_accelerator_modifier',
    'irons_artifice:mechanical_repeater_modifier',
    'irons_artifice:musket',

    // --- Create (Kinetic Contraptions, Bearings, Pistons, Attachments, etc.) ---
    'create:weighted_ejector',
    'create:mechanical_piston',
    'create:sticky_mechanical_piston',
    'create:piston_extension_pole',
    'create:gantry_carriage',
    'create:gantry_shaft',
    'create:clockwork_bearing',
    'create:mechanical_bearing',
    'create:redstone_contact',
    'create:portable_storage_interface',
    'create:mechanical_harvester',
    'create:mechanical_plough',
    'create:mechanical_roller',
    'create:mechanical_drill',
    'create:mechanical_saw',
    'create:contraption_controls',
    'create:deployer',
    'create:super_glue',
    'create:golden_sheet',
    'create:mechanical_crafter',
    'create:sequenced_gearshift',
    'create:elevator_pulley',
    'create:controller_rail',
    'create:mechanical_press',
    'create:gearshift',
    'create:adjustable_chain_gearshift',
    'create:clutch',

    // --- Vanilla Minecraft (Diamond Horse Armor) ---
    'minecraft:diamond_horse_armor',

    // --- Iron's Artifice (Suppressor) ---
    'irons_artifice:suppressor_attachment_modifier',

    // --- Epic Knights (Diamond Weapons & Shields) ---
    'magistuarmory:diamond_heatershield',
    'magistuarmory:diamond_target',
    'magistuarmory:diamond_rondache',
    'magistuarmory:diamond_buckler',
    'magistuarmory:diamond_tartsche',
    'magistuarmory:diamond_ellipticalshield',
    'magistuarmory:diamond_roundshield',
    'magistuarmory:diamond_pavese',
    'magistuarmory:diamond_kiteshield',
    'magistuarmory:diamond_stylet',
    'magistuarmory:diamond_shortsword',
    'magistuarmory:diamond_katzbalger',
    'magistuarmory:diamond_pike',
    'magistuarmory:diamond_ranseur',
    'magistuarmory:diamond_ahlspiess',
    'magistuarmory:diamond_chivalrylance',
    'magistuarmory:diamond_bastardsword',
    'magistuarmory:diamond_estoc',
    'magistuarmory:diamond_claymore',
    'magistuarmory:diamond_zweihander',
    'magistuarmory:diamond_flamebladedsword',
    'magistuarmory:diamond_lochaberaxe',
    'magistuarmory:diamond_concavehalberd',
    'magistuarmory:diamond_heavymace',
    'magistuarmory:diamond_heavywarhammer',
    'magistuarmory:diamond_lucernhammer',
    'magistuarmory:diamond_morgenstern',
    'magistuarmory:diamond_chainmorgenstern',
    'magistuarmory:diamond_guisarme',

    // --- Create (Copper Nugget replaced by Overgeared) ---
    'create:copper_nugget',

    // --- Knights & Heraldry (Weapons & Ammunition) ---
    'knightsheraldry:dagger',
    'knightsheraldry:stiletto',
    'knightsheraldry:rapier',
    'knightsheraldry:sword',
    'knightsheraldry:v_sword',
    'knightsheraldry:arming_sword',
    'knightsheraldry:axe',
    'knightsheraldry:broad_axe',
    'knightsheraldry:crooked_axe',
    'knightsheraldry:straight_crooked_axe',
    'knightsheraldry:mace',
    'knightsheraldry:spiked_mace',
    'knightsheraldry:flail',
    'knightsheraldry:ball_flail',
    'knightsheraldry:hammer',
    'knightsheraldry:war_hammer',
    'knightsheraldry:longsword',
    'knightsheraldry:v_longsword',
    'knightsheraldry:falchion',
    'knightsheraldry:scimitar',
    'knightsheraldry:pitchfork',
    'knightsheraldry:spear',
    'knightsheraldry:pike',
    'knightsheraldry:billhook',
    'knightsheraldry:glaive',
    'knightsheraldry:curved_glaive',
    'knightsheraldry:halberd',
    'knightsheraldry:lance',
    'knightsheraldry:wooden_lance',
    'knightsheraldry:poleaxe',
    'knightsheraldry:polehammer',
    'knightsheraldry:bec_de_corbin',
    'knightsheraldry:morning_star',
    'knightsheraldry:bardiche',
    'knightsheraldry:greatsword',
    'knightsheraldry:claymore',
    'knightsheraldry:flamberge',
    'knightsheraldry:zweihander',
    'knightsheraldry:wardart',
    'knightsheraldry:longbow',
    'knightsheraldry:heavy_crossbow',
    'knightsheraldry:arquebus',
    'knightsheraldry:handgonne',
    'knightsheraldry:swallowtail_arrow',
    'knightsheraldry:bodkin_arrow',
    'knightsheraldry:broadhead_arrow',
    'knightsheraldry:cloth_arrow',

    // --- Knights & Heraldry (Pieces, Heads, Attachments & Manuscripts) ---
    'knightsheraldry:kettle_piece',
    'knightsheraldry:nasal_piece',
    'knightsheraldry:burgonet_piece',
    'knightsheraldry:sallet_piece',
    'knightsheraldry:morion_piece',
    'knightsheraldry:armet_piece',
    'knightsheraldry:cage_piece',
    'knightsheraldry:great_helmet_piece',
    'knightsheraldry:close_helmet_piece',
    'knightsheraldry:stiletto_head',
    'knightsheraldry:sword_head',
    'knightsheraldry:falchion_head',
    'knightsheraldry:rapier_head',
    'knightsheraldry:axe_head',
    'knightsheraldry:hammer_head',
    'knightsheraldry:mace_head',
    'knightsheraldry:halberd_head',
    'knightsheraldry:billhook_head',
    'knightsheraldry:longsword_head',
    'knightsheraldry:bascinet_piece',
    'knightsheraldry:barbute_piece',
    'knightsheraldry:pitchfork_head',
    'knightsheraldry:spear_head',
    'knightsheraldry:greatsword_head',
    'knightsheraldry:dagger_head',
    'knightsheraldry:bevor',
    'knightsheraldry:visor',
    'knightsheraldry:falling_buffe',
    'knightsheraldry:cuirass_piece',
    'knightsheraldry:maximilian_piece',
    'knightsheraldry:frogmouth_piece',
    'knightsheraldry:harness_piece',
    'knightsheraldry:spaulders_piece',
    'knightsheraldry:manuscript_sallet',
    'knightsheraldry:manuscript_kettle',
    'knightsheraldry:manuscript_cage',
    'knightsheraldry:manuscript_great_helmet',
    'knightsheraldry:manuscript_close_helmet',
    'knightsheraldry:manuscript_frogmouth',
    'knightsheraldry:manuscript_visor',
    'knightsheraldry:manuscript_maximilian',
    'knightsheraldry:manuscript_falling_buffe',
    'knightsheraldry:manuscript_spear',
    'knightsheraldry:manuscript_greatsword',
    'knightsheraldry:manuscript_longsword',
    'knightsheraldry:manuscript_halberd',
    'knightsheraldry:manuscript_mace',
    'knightsheraldry:manuscript_hammer',
    'knightsheraldry:manuscript_sword',
    'knightsheraldry:manuscript_dagger',
    'knightsheraldry:manuscript_axe',
    'knightsheraldry:manuscript_armet',
    'knightsheraldry:manuscript_morion',
    'knightsheraldry:manuscript_burgonet',
    'knightsheraldry:manuscript_nasal',
    'knightsheraldry:manuscript_barbute',
    'knightsheraldry:manuscript_pitchfork',
    'knightsheraldry:manuscript_bascinet',
    'knightsheraldry:manuscript_bevor',
    'knightsheraldry:manuscript_aventail',
    'knightsheraldry:manuscript_cuirass',
    'knightsheraldry:manuscript_plackart',
    'knightsheraldry:manuscript_tassets',
    'knightsheraldry:manuscript_rim_guards',
    'knightsheraldry:manuscript_besagews',
    'knightsheraldry:manuscript_harness',
    'knightsheraldry:manuscript_spaulders',
    'knightsheraldry:manuscript_cloth',
    'knightsheraldry:manuscript_broadhead',
    'knightsheraldry:manuscript_bodkin',
    'knightsheraldry:manuscript_swallowtail',
    'knightsheraldry:manuscript_barding',
    'knightsheraldry:manuscript_sabatons',
    'knightsheraldry:manuscript_greaves',
    'knightsheraldry:manuscript_cuisses',

    // --- Epic Knights (Armor, Helmets & Materials replaced by Overgeared / Knights & Heraldry) ---
    'magistuarmory:steel_plate',
    'magistuarmory:steel_ingot',
    'magistuarmory:barbute',
    'magistuarmory:cuirassier_helmet',
    'magistuarmory:kettlehat',
    'magistuarmory:norman_helmet',
    'magistuarmory:bascinet',
    'magistuarmory:armet',
    'magistuarmory:chainmail_helmet',
    'magistuarmory:chainmail_chestplate',
    'magistuarmory:chainmail_leggings',
    'magistuarmory:brigandine_chestplate',

    // --- Vanilla Leather & Chainmail Armor ---
    'minecraft:leather_helmet',
    'minecraft:leather_chestplate',
    'minecraft:leather_leggings',
    'minecraft:leather_boots',
    'minecraft:chainmail_helmet',
    'minecraft:chainmail_chestplate',
    'minecraft:chainmail_leggings',
    'minecraft:chainmail_boots',

    // --- Epic Knights Armor (User Request) ---
    'magistuarmory:shishak',
    'magistuarmory:xivcenturyknight_chestplate',
    'magistuarmory:xivcenturyknight_leggings',
    'magistuarmory:xivcenturyknight_boots',
    'magistuarmory:wingedhussar_chestplate',
    'magistuarmory:cuirassier_chestplate',
    'magistuarmory:grand_bascinet',
    'magistuarmory:kastenbrust_chestplate',
    'magistuarmory:kastenbrust_leggings',
    'magistuarmory:kastenbrust_boots',
    'magistuarmory:jousting_chestplate',
    'magistuarmory:jousting_leggings',
    'magistuarmory:jousting_boots',
    'magistuarmory:knight_chestplate',
    'magistuarmory:knight_leggings',
    'magistuarmory:knight_boots',
    'magistuarmory:stechhelm',
    'magistuarmory:gothic_boots',
    'magistuarmory:gothic_chestplate',
    'magistuarmory:gothic_leggings',
    'magistuarmory:maximilian_helmet',
    'magistuarmory:maximilian_chestplate',
    'magistuarmory:maximilian_leggings',
    'magistuarmory:maximilian_boots',
    'magistuarmory:sallet',
    'magistuarmory:platemail_chestplate',
    'magistuarmory:platemail_leggings',
    'magistuarmory:crusader_chestplate',
    'magistuarmory:crusader_leggings',
    'magistuarmory:greathelm',
    'magistuarmory:halfarmor_chestplate',
    'magistuarmory:ceremonialarmet',
    'magistuarmory:ceremonial_chestplate',
    'magistuarmory:ceremonial_boots',
    'magistuarmory:face_helmet',
    'magistuarmory:lamellar_chestplate',

    // --- Knights & Heraldry (Horse Barding) ---
    'knightsheraldry:horse_barding',
    'knightsheraldry:golden_horse_barding',
    'knightsheraldry:dark_horse_barding',

    // --- Overgeared (Copper & Steel Armor) ---
    'overgeared:copper_helmet',
    'overgeared:copper_chestplate',
    'overgeared:copper_leggings',
    'overgeared:copper_boots',
    'overgeared:steel_helmet',
    'overgeared:steel_chestplate',
    'overgeared:steel_leggings',
    'overgeared:steel_boots',
    'overgeared:heated_silver_ingot',

    // --- Miscellaneous Items ---
    'minecraft:shield',
    'stoneycore:smithing_hammer',
    'stoneycore:tongs',
    'interactic:item_filter',

    // --- StoneyCore (Removed items) ---
    'stoneycore:black_powder',
    'stoneycore:hot_iron',
    'stoneycore:crown',
    'stoneycore:craftman_anvil',

    // --- Bosses'Rise (Knight Armor) ---
    'block_factorys_bosses:knight_helmet',
    'block_factorys_bosses:knight_chestplate',
    'block_factorys_bosses:knight_leggings',
    'block_factorys_bosses:knight_boots',

    // --- Epic Knights (Helmet Decorations) ---
    'magistuarmory:torse_and_mantle_decoration',
    'magistuarmory:gazelle_horns_decoration',
    'magistuarmory:duck_decoration',
    'magistuarmory:spike_decoration',
    'magistuarmory:horse_decoration',
    'magistuarmory:crown_decoration',
    'magistuarmory:flowercrown_decoration',
    'magistuarmory:unicorn_decoration',
    'magistuarmory:bullhorns_decoration',
    'magistuarmory:dragon_decoration',
    'magistuarmory:minicrown_decoration',
    'magistuarmory:torse_decoration',
    'magistuarmory:two_plumes_decoration',
    'magistuarmory:antlers_decoration',
    'magistuarmory:big_plume_decoration',
    'magistuarmory:plume_left_decoration',
    'magistuarmory:plume_middle_decoration',
    'magistuarmory:plume_right_decoration',
    'magistuarmory:bear_decoration',
    'magistuarmory:lily_decoration',
    'magistuarmory:lion_decoration',
    'magistuarmory:demon_horns_decoration',
    'magistuarmory:feathers_decoration',
    'magistuarmory:viking_horns_decoration',
    'magistuarmory:griffin_decoration',
    'magistuarmory:ecranche_decoration',
    'magistuarmory:hood_decoration',
    'magistuarmory:rondel_decoration',

    // --- Mowzie's Mobs (Removed gear, weapons & abilities) ---
    'mowziesmobs:grant_suns_blessing',
    'mowziesmobs:ice_crystal',
    'mowziesmobs:wrought_helmet',
    'mowziesmobs:dart',
    'mowziesmobs:blowgun',
    'mowziesmobs:spear',
    'mowziesmobs:geomancer_beads',
    'mowziesmobs:geomancer_robe',
    'mowziesmobs:geomancer_belt',
    'mowziesmobs:geomancer_sandals',
    'mowziesmobs:earthrend_gauntlet',
    'mowziesmobs:sculptor_staff',

    // --- Bosses'Rise (Dragon Bone Items & Armor) ---
    'block_factorys_bosses:dragon_bone',
    'block_factorys_bosses:dragon_bones_chestplate',
    'block_factorys_bosses:dragon_bones_leggings',
    'block_factorys_bosses:dragon_bones_boots',

    // --- Bosses'Rise (Removed Mobs & Bosses: Spawn Eggs) ---
    'block_factorys_bosses:yeti_spawn_egg',
    'block_factorys_bosses:sandworm_spawn_egg',
    'block_factorys_bosses:kraken_spawn_egg',
    'block_factorys_bosses:pirate_captain_spawn_egg',
    'block_factorys_bosses:pirate_rook_spawn_egg',
    'block_factorys_bosses:crossbow_pirate_spawn_egg',

    // --- Bosses'Rise (Removed Bosses Exclusive Items & Blocks) ---
    'block_factorys_bosses:ice_gauntlet',
    'block_factorys_bosses:sandworm_gauntlet',
    'block_factorys_bosses:kraken_tooth',
    'block_factorys_bosses:kraken_trident',
    'block_factorys_bosses:undying_tentacle',
    'block_factorys_bosses:kraken_spawner',
    'block_factorys_bosses:kraken_cannon_item',
    'block_factorys_bosses:pirate_saber',
    'block_factorys_bosses:anchor',
    'block_factorys_bosses:cannonball',
    'block_factorys_bosses:net',
    'block_factorys_bosses:rope_roll',
    'block_factorys_bosses:ship_lantern',
    'block_factorys_bosses:ship_steering_wheel',
    'block_factorys_bosses:guardrail',
    'block_factorys_bosses:guardrail_diagonal',
    'block_factorys_bosses:coin_pile',
    'block_factorys_bosses:plank',
    'block_factorys_bosses:big_oak_planks',
    'block_factorys_bosses:big_oak_planks_broken',
    'block_factorys_bosses:big_oak_planks_cracked',
    'block_factorys_bosses:big_oak_planks_straight',
    'block_factorys_bosses:big_oak_planks_variation',
    'block_factorys_bosses:big_oak_planks_wet',
    'block_factorys_bosses:big_oak_planks_wet_broken',
    'block_factorys_bosses:big_oak_planks_wet_cracked',
    'block_factorys_bosses:big_oak_planks_wet_straight',
    'block_factorys_bosses:big_oak_planks_wet_variation',
    'block_factorys_bosses:crate',

    // --- Compat Delight (All Non-Naturalist Features - Keeping ONLY Naturalist) ---
    'compatdelight:allium_cake',
    'compatdelight:allium_shake',
    'compatdelight:bamboo_box',
    'compatdelight:bamboo_cake',
    'compatdelight:bamboo_cookie',
    'compatdelight:bamboo_juice',
    'compatdelight:bamboo_knife',
    'compatdelight:bamboo_pasta',
    'compatdelight:bamboo_pie',
    'compatdelight:bamboo_porridge',
    'compatdelight:bamboo_rice',
    'compatdelight:bamboo_stew',
    'compatdelight:bamboo_tea',
    'compatdelight:bamboo_tube',
    'compatdelight:brain_coral_cookie',
    'compatdelight:brain_coral_ice_cream',
    'compatdelight:brain_coral_knife',
    'compatdelight:brain_coral_pasta',
    'compatdelight:brain_coral_pie',
    'compatdelight:brain_jem',
    'compatdelight:bubble_coral_ice_cream',
    'compatdelight:bubble_coral_juice',
    'compatdelight:bubble_jem',
    'compatdelight:burning_bluff_rod',
    'compatdelight:butter_bottle',
    'compatdelight:cactus_cookie',
    'compatdelight:cactus_pie',
    'compatdelight:canned_cucumber',
    'compatdelight:caramel',
    'compatdelight:cherry_cookie',
    'compatdelight:cherry_ice_cream',
    'compatdelight:cherry_jem',
    'compatdelight:cherry_juice',
    'compatdelight:cherry_pie',
    'compatdelight:chocolate_caramel',
    'compatdelight:chocolate_crunch_bar',
    'compatdelight:chocolate_filled_marshmallow',
    'compatdelight:chocolate_wafer_bar',
    'compatdelight:chopsticks',
    'compatdelight:cleaver',
    'compatdelight:cobweb_pasta',
    'compatdelight:cobweb_pasta_with_dripstone',
    'compatdelight:cooked_bamboo',
    'compatdelight:cooked_dragon_egg',
    'compatdelight:cooked_dripleaf',
    'compatdelight:cooked_eggplant_salad',
    'compatdelight:cooked_foliaath',
    'compatdelight:cooked_glow_spruit',
    'compatdelight:cooked_grottol_meat',
    'compatdelight:cooked_mossy_shard',
    'compatdelight:cooked_naga_meat',
    'compatdelight:cooked_sculk_vein',
    'compatdelight:cooked_smores',
    'compatdelight:cooked_umvuthana',
    'compatdelight:coral_jelly',
    'compatdelight:coral_kelp_roll',
    'compatdelight:coral_kelp_roll_slice',
    'compatdelight:cornflower_cookie',
    'compatdelight:cornflower_pie',
    'compatdelight:crushed_pepper',
    'compatdelight:cucumber',
    'compatdelight:cucumber_box',
    'compatdelight:cup',
    'compatdelight:cut_cooked_grottol_meat',
    'compatdelight:cut_cooked_naga_meat',
    'compatdelight:cut_cooked_umvuthana',
    'compatdelight:cut_cucumber',
    'compatdelight:cut_eggplant',
    'compatdelight:cut_frostmaw_steak',
    'compatdelight:cut_garlic',
    'compatdelight:cut_grottol_meat',
    'compatdelight:cut_naga_meat',
    'compatdelight:cut_peas',
    'compatdelight:cut_umvuthana',
    'compatdelight:dandelion_soup',
    'compatdelight:dark_chocolate_bar',
    'compatdelight:dragon_egg_soup',
    'compatdelight:dripstone_knife',
    'compatdelight:edible_iron_piece',
    'compatdelight:eggplant',
    'compatdelight:ender_dragon_and_ender_egg',
    'compatdelight:ender_dragon_blood',
    'compatdelight:ender_dragon_sandwich',
    'compatdelight:ender_dragon_steak',
    'compatdelight:ender_dragon_stew',
    'compatdelight:fire_coral_cider',
    'compatdelight:fire_coral_knife',
    'compatdelight:fire_coral_salad',
    'compatdelight:fire_jem',
    'compatdelight:flower_honey',
    'compatdelight:flower_salad',
    'compatdelight:fork',
    'compatdelight:frostmaw_potato',
    'compatdelight:frostmaw_steak',
    'compatdelight:garlic',
    'compatdelight:geomancer_shard',
    'compatdelight:glow_berries_cookie',
    'compatdelight:glow_berries_ice_cream',
    'compatdelight:glow_berries_jem',
    'compatdelight:glow_berries_salad',
    'compatdelight:glow_berries_stew',
    'compatdelight:glow_berry_lolipop',
    'compatdelight:glow_lichen_jem',
    'compatdelight:glow_spruit',
    'compatdelight:glow_spruit_sandwich',
    'compatdelight:glowing_jelly_bowl',
    'compatdelight:glowing_jelly_box',
    'compatdelight:glowing_jelly_bread',
    'compatdelight:glowing_jelly_ice_cream',
    'compatdelight:graham_cracker',
    'compatdelight:grottol_meat',
    'compatdelight:grottol_wrap',
    'compatdelight:hamburger_of_umvuthana',
    'compatdelight:hamburger_of_warden',
    'compatdelight:honey_bar',
    'compatdelight:honey_bread',
    'compatdelight:honey_cookie',
    'compatdelight:honey_sandwich',
    'compatdelight:honey_yougurt',
    'compatdelight:horn_coral_cookie',
    'compatdelight:horn_coral_knife',
    'compatdelight:horn_coral_pie',
    'compatdelight:horn_jem',
    'compatdelight:horn_sauce',
    'compatdelight:ice_icecream',
    'compatdelight:ice_sandwich',
    'compatdelight:kelp_pie',
    'compatdelight:lolipop',
    'compatdelight:marinated_naga_heart',
    'compatdelight:marinated_naga_heart_block',
    'compatdelight:marinated_nagi_tail',
    'compatdelight:marshmallow',
    'compatdelight:milk_chocolate_bar',
    'compatdelight:mix_vegetable_salad',
    'compatdelight:moss_knife',
    'compatdelight:naga_heart',
    'compatdelight:naga_meat',
    'compatdelight:naga_soup',
    'compatdelight:nagi_tail',
    'compatdelight:oxeye_daisy_shake',
    'compatdelight:oxeye_daisy_tea',
    'compatdelight:painted_acacia_cabinet',
    'compatdelight:pasta_with_mangrove',
    'compatdelight:peach_blossom',
    'compatdelight:peach_leaf',
    'compatdelight:peas',
    'compatdelight:pepper',
    'compatdelight:pepper_item',
    'compatdelight:petal_cookie',
    'compatdelight:petal_tea',
    'compatdelight:pickled_cucumber',
    'compatdelight:piece_bamboo',
    'compatdelight:poppy_cookie',
    'compatdelight:poppy_pie',
    'compatdelight:red_mushroom_pie',
    'compatdelight:roots_cookie',
    'compatdelight:roots_jem',
    'compatdelight:salt',
    'compatdelight:sculk_cider',
    'compatdelight:sculk_jem',
    'compatdelight:sculk_stew',
    'compatdelight:sculk_vein_knife',
    'compatdelight:sea_pickle_jem',
    'compatdelight:sea_pickle_shake',
    'compatdelight:smores',
    'compatdelight:spices',
    'compatdelight:spoon',
    'compatdelight:suns_cake',
    'compatdelight:suns_knife',
    'compatdelight:suns_pie',
    'compatdelight:suns_shake',
    'compatdelight:sweet_berries_ice_cream',
    'compatdelight:sweet_berries_juice',
    'compatdelight:sweet_berries_lolipop',
    'compatdelight:sweetener',
    'compatdelight:thatch_dough',
    'compatdelight:toasted_marshmallow',
    'compatdelight:tube_coral_cookie',
    'compatdelight:tube_coral_knife',
    'compatdelight:tube_coral_pie',
    'compatdelight:tube_coral_wrap',
    'compatdelight:tube_jem',
    'compatdelight:umvuthana',
    'compatdelight:vegetable_salad',
    'compatdelight:void_bone',
    'compatdelight:void_bread',
    'compatdelight:void_carrot',
    'compatdelight:void_dog_food',
    'compatdelight:void_ice_cream',
    'compatdelight:void_jem',
    'compatdelight:void_pie',
    'compatdelight:void_potato',
    'compatdelight:void_shake',
    'compatdelight:void_steak',
    'compatdelight:warden_meat',
    'compatdelight:warden_roll',
    'compatdelight:warden_stew',
    'compatdelight:weeping_vines_pasta',
    'compatdelight:weeping_vines_with_meatballs',
    'compatdelight:wither_meat',
    'compatdelight:wither_meat_stick',
    'compatdelight:wither_rose_juice',
    'compatdelight:wither_rose_shake',
    // --- MCA (Removed Items) ---
    'mca:needle_and_thread',
    'mca:comb',
    'mca:rose_gold_dust',
    'mca:rose_gold_block',
    'mca:wedding_ring_rg',
    'mca:engagement_ring_rg',
    'mca:rose_gold_ingot',
    // --- Overgeared (Replaced/Removed) ---
    'overgeared:empty_blueprint',
];

const REMOVED_SET = new Set(REMOVED_ITEMS);

// Knights & Heraldry Armor Items with specific attribute modifiers
const KH_QUILTED_COIF = 'knightsheraldry:quilted_coif[attribute_modifiers={modifiers:[{amount:0.005d,id:"stoneycore:deflect_chance.head",operation:"add_value",slot:"head",type:"stoneycore:deflect_chance"},{amount:1.0d,id:"minecraft:generic.armor.head",operation:"add_value",slot:"head",type:"minecraft:generic.armor"}]}]';
const KH_GAMBESON = 'knightsheraldry:gambeson[attribute_modifiers={modifiers:[{amount:0.025d,id:"stoneycore:deflect_chance.chest",operation:"add_value",slot:"chest",type:"stoneycore:deflect_chance"},{amount:4.0d,id:"minecraft:generic.armor.chest",operation:"add_value",slot:"chest",type:"minecraft:generic.armor"}]}]';
const KH_GAMBESON_BREECHES = 'knightsheraldry:gambeson_breeches[attribute_modifiers={modifiers:[{amount:0.01d,id:"stoneycore:deflect_chance.legs",operation:"add_value",slot:"legs",type:"stoneycore:deflect_chance"},{amount:2.0d,id:"minecraft:generic.armor.legs",operation:"add_value",slot:"legs",type:"minecraft:generic.armor"}]}]';
const KH_GAMBESON_BOOTS = 'knightsheraldry:gambeson_boots[attribute_modifiers={modifiers:[{amount:0.002d,id:"stoneycore:deflect_chance.feet",operation:"add_value",slot:"feet",type:"stoneycore:deflect_chance"},{amount:1.0d,id:"minecraft:generic.armor.feet",operation:"add_value",slot:"feet",type:"minecraft:generic.armor"}]}]';

const KH_MAIL_COIF = 'knightsheraldry:mail_coif[attribute_modifiers={modifiers:[{amount:0.04d,id:"stoneycore:deflect_chance.head",operation:"add_value",slot:"head",type:"stoneycore:deflect_chance"},{amount:2.0d,id:"minecraft:generic.armor.head",operation:"add_value",slot:"head",type:"minecraft:generic.armor"}]}]';
const KH_HAUBERK = 'knightsheraldry:hauberk[attribute_modifiers={modifiers:[{amount:0.07d,id:"stoneycore:deflect_chance.chest",operation:"add_value",slot:"chest",type:"stoneycore:deflect_chance"},{amount:6.0d,id:"minecraft:generic.armor.chest",operation:"add_value",slot:"chest",type:"minecraft:generic.armor"}]}]';
const KH_MAIL_BREECHES = 'knightsheraldry:mail_breeches[attribute_modifiers={modifiers:[{amount:0.05d,id:"stoneycore:deflect_chance.legs",operation:"add_value",slot:"legs",type:"stoneycore:deflect_chance"},{amount:5.0d,id:"minecraft:generic.armor.legs",operation:"add_value",slot:"legs",type:"minecraft:generic.armor"}]}]';
const KH_MAIL_BOOTS = 'knightsheraldry:mail_boots[attribute_modifiers={modifiers:[{amount:0.02d,id:"stoneycore:deflect_chance.feet",operation:"add_value",slot:"feet",type:"stoneycore:deflect_chance"},{amount:2.0d,id:"minecraft:generic.armor.feet",operation:"add_value",slot:"feet",type:"minecraft:generic.armor"}]}]';

ServerEvents.recipes(event => {
    // 0. Ensure Crafting Table & Stick recipes for all planks (vanilla, ghosts:haunted_planks, infernalexp, etc.)
    event.shaped('minecraft:crafting_table', [
        '##',
        '##'
    ], {
        '#': '#minecraft:planks'
    }).id('minecraft:crafting_table');

    event.shaped('minecraft:crafting_table', [
        '##',
        '##'
    ], {
        '#': 'ghosts:haunted_planks'
    }).id('ghosts:crafting_table_from_haunted_planks');

    event.shaped('4x minecraft:stick', [
        '#',
        '#'
    ], {
        '#': '#minecraft:planks'
    }).id('minecraft:stick');

    event.shaped('4x minecraft:stick', [
        '#',
        '#'
    ], {
        '#': 'ghosts:haunted_planks'
    }).id('ghosts:stick_from_haunted_planks');

    // 1. Replace Create sheets & Epic Knights plates with Overgeared plates, and Create copper nugget with Overgeared copper nugget
        // Replace MCA Rose Gold Ingot with Create Brass Ingot in recipes
    event.replaceInput({ input: 'mca:rose_gold_ingot' }, 'mca:rose_gold_ingot', 'create:brass_ingot');
    event.replaceInput({}, 'mca:rose_gold_ingot', 'create:brass_ingot');

    event.replaceInput({ input: 'create:copper_sheet' }, 'create:copper_sheet', 'overgeared:copper_plate');
    event.replaceInput({ input: 'create:iron_sheet' }, 'create:iron_sheet', 'overgeared:iron_plate');
    event.replaceInput({ input: 'create:golden_sheet' }, 'create:golden_sheet', 'overgeared_epic_knights:gold_plate');
    event.replaceInput({}, 'create:copper_sheet', 'overgeared:copper_plate');
    event.replaceInput({}, 'create:iron_sheet', 'overgeared:iron_plate');
    event.replaceInput({}, 'create:golden_sheet', 'overgeared_epic_knights:gold_plate');

    // Replace Epic Knights steel plate everywhere with Overgeared steel plate
    event.replaceInput({ input: 'magistuarmory:steel_plate' }, 'magistuarmory:steel_plate', 'overgeared:steel_plate');
    event.replaceInput({}, 'magistuarmory:steel_plate', 'overgeared:steel_plate');
    event.replaceOutput({ output: 'magistuarmory:steel_plate' }, 'magistuarmory:steel_plate', 'overgeared:steel_plate');
    event.replaceOutput({}, 'magistuarmory:steel_plate', 'overgeared:steel_plate');

    // Replace Epic Knights steel ingot everywhere with Overgeared steel ingot
    event.replaceInput({ input: 'magistuarmory:steel_ingot' }, 'magistuarmory:steel_ingot', 'overgeared:steel_ingot');
    event.replaceInput({}, 'magistuarmory:steel_ingot', 'overgeared:steel_ingot');
    event.replaceOutput({ output: 'magistuarmory:steel_ingot' }, 'magistuarmory:steel_ingot', 'overgeared:steel_ingot');
    event.replaceOutput({}, 'magistuarmory:steel_ingot', 'overgeared:steel_ingot');

    // Replace Epic Knights brigandine chestplate everywhere with Knights & Heraldry brigandine
    event.replaceInput({ input: 'magistuarmory:brigandine_chestplate' }, 'magistuarmory:brigandine_chestplate', 'knightsheraldry:brigandine');
    event.replaceInput({}, 'magistuarmory:brigandine_chestplate', 'knightsheraldry:brigandine');
    event.replaceOutput({ output: 'magistuarmory:brigandine_chestplate' }, 'magistuarmory:brigandine_chestplate', 'knightsheraldry:brigandine');
    event.replaceOutput({}, 'magistuarmory:brigandine_chestplate', 'knightsheraldry:brigandine');

    // Replace Create copper nugget everywhere with Overgeared copper nugget
    event.replaceInput({ input: 'create:copper_nugget' }, 'create:copper_nugget', 'overgeared:copper_nugget');
    event.replaceInput({}, 'create:copper_nugget', 'overgeared:copper_nugget');

    // Copper Ingot <-> Overgeared Copper Nugget conversion
    event.shapeless('9x overgeared:copper_nugget', ['#c:ingots/copper']);
    event.shaped('minecraft:copper_ingot', [
        'NNN',
        'NNN',
        'NNN'
    ], {
        N: 'overgeared:copper_nugget'
    });

    // 2. Add Create mechanical pressing recipes for Overgeared plates (from ingots)
    event.custom({
        type: 'create:pressing',
        ingredients: [
            { tag: 'c:ingots/copper' }
        ],
        results: [
            { id: 'overgeared:copper_plate' }
        ]
    });
    event.custom({
        type: 'create:pressing',
        ingredients: [
            { tag: 'c:ingots/iron' }
        ],
        results: [
            { id: 'overgeared:iron_plate' }
        ]
    });
    event.custom({
        type: 'create:pressing',
        ingredients: [
            { tag: 'c:ingots/gold' }
        ],
        results: [
            { id: 'overgeared_epic_knights:gold_plate' }
        ]
    });
    event.custom({
        type: 'create:pressing',
        ingredients: [
            { tag: 'c:ingots/steel' }
        ],
        results: [
            { id: 'overgeared:steel_plate' }
        ]
    });

    // 3. Flintlock recipe with iron ingot and clockwork components
    event.remove({ id: 'irons_artifice:flintlock' });
    event.remove({ output: 'irons_artifice:flintlock' });
    event.shaped('irons_artifice:flintlock', [
        'I  ',
        ' IC',
        ' LB'
    ], {
        I: 'minecraft:iron_ingot',
        C: 'irons_artifice:clockwork_components',
        L: '#minecraft:logs',
        B: 'irons_artifice:blackpowder'
    });

    // 3b. Musket recipe (commented out as musket is temporarily removed from the pack)
    // event.remove({ id: 'irons_artifice:musket' });
    // event.remove({ output: 'irons_artifice:musket' });
    // event.shaped('irons_artifice:musket', [
    //     'I  ',
    //     ' MF',
    //     ' LB'
    // ], {
    //     I: 'minecraft:netherite_ingot',
    //     M: 'irons_artifice:simple_mechanical_components',
    //     F: 'minecraft:flint_and_steel',
    //     L: '#minecraft:logs',
    //     B: 'irons_artifice:blackpowder'
    // });

    // 3bb. Chain forging recipe on Overgeared anvil (iron only, zinc & crafting table crafts removed)
    event.remove({ id: 'minecraft:chain' });
    event.remove({ output: 'minecraft:chain' });
    event.remove({ id: 'create:crafting/appliances/chain_from_zinc' });
    event.custom({
        type: 'overgeared:forging',
        hammering: 2,
        has_quality: false,
        key: {
            'N': { item: 'minecraft:iron_nugget' },
            '#': { item: 'minecraft:iron_ingot' }
        },
        need_quenching: false,
        pattern: [
            'N',
            '#',
            'N'
        ],
        result: {
            count: 1,
            id: 'minecraft:chain'
        },
        show_notification: false,
        tier: 'stone'
    });

    // 3c. Farmer's Delight Diamond Knife using Overgeared Diamond Upgrade Smithing Template
    event.remove({ id: 'farmersdelight:diamond_knife' });
    event.remove({ output: 'farmersdelight:diamond_knife' });
    event.custom({
        type: 'minecraft:smithing_transform',
        template: { item: 'overgeared:diamond_upgrade_smithing_template' },
        base: { item: 'farmersdelight:iron_knife' },
        addition: { item: 'minecraft:diamond' },
        result: { count: 1, id: 'farmersdelight:diamond_knife' }
    });

    // 3d. Firework Rockets using irons_artifice:blackpowder for all 3 flight levels
    event.remove({ output: 'minecraft:firework_rocket' });
    event.remove({ id: 'minecraft:firework_rocket' });
    event.remove({ type: 'minecraft:crafting_special_firework_rocket' });
    event.shapeless(Item.of('minecraft:firework_rocket[minecraft:fireworks={flight_duration:1}]', 3), [
        'minecraft:paper',
        'irons_artifice:blackpowder'
    ]);
    event.shapeless(Item.of('minecraft:firework_rocket[minecraft:fireworks={flight_duration:2}]', 3), [
        'minecraft:paper',
        'irons_artifice:blackpowder',
        'irons_artifice:blackpowder'
    ]);
    event.shapeless(Item.of('minecraft:firework_rocket[minecraft:fireworks={flight_duration:3}]', 3), [
        'minecraft:paper',
        'irons_artifice:blackpowder',
        'irons_artifice:blackpowder',
        'irons_artifice:blackpowder'
    ]);

    // 4. Overgeared forging recipe for Create brass sheet
    event.custom({
        type: 'overgeared:forging',
        hammering: 3,
        has_quality: false,
        key: {
            '#': {
                tag: 'c:ingots/brass'
            }
        },
        need_quenching: false,
        pattern: [
            '#'
        ],
        result: {
            count: 1,
            id: 'create:brass_sheet'
        },
        show_notification: false,
        tier: 'stone'
    });

    // 5. Icy's Better Horses forging recipes (upgraded saddle & horse hooves gear)
    event.remove({ id: 'icys-better-horses:upgraded_saddle' });
    event.remove({ id: 'icys-better-horses:horse_hooves_gear' });

    event.custom({
        type: 'overgeared:forging',
        hammering: 5,
        has_quality: false,
        key: {
            'P': {
                item: 'overgeared:steel_plate'
            },
            'S': {
                item: 'minecraft:saddle'
            },
            'C': {
                tag: 'c:ingots/copper'
            }
        },
        need_quenching: false,
        pattern: [
            'PPP',
            'PSP',
            'CCC'
        ],
        result: {
            count: 1,
            id: 'icys-better-horses:upgraded_saddle'
        },
        show_notification: false,
        tier: 'stone'
    });

    event.custom({
        type: 'overgeared:forging',
        hammering: 3,
        has_quality: false,
        key: {
            '#': {
                item: 'overgeared:steel_plate'
            }
        },
        need_quenching: false,
        pattern: [
            '#'
        ],
        result: {
            count: 1,
            id: 'icys-better-horses:horse_hooves_gear'
        },
        show_notification: false,
        tier: 'stone'
    });

    // 6. Diamond <-> Diamond Shard crafting
    event.shaped('minecraft:diamond', [
        'SSS',
        'SSS',
        'SSS'
    ], {
        S: 'overgeared:diamond_shard'
    });
    event.shapeless('9x overgeared:diamond_shard', ['minecraft:diamond']);

    // 7. Tall Candles & Tall Candles Cross from brass or iron
    event.remove({ id: 'block_factorys_bosses:lighting/candles_extra' });

    // Brass recipes
    event.shaped('block_factorys_bosses:tall_candles_cross', [
        'OOO',
        'O#O',
        '.#.'
    ], {
        '#': '#c:ingots/brass',
        '.': '#c:nuggets/brass',
        'O': '#minecraft:candles'
    });

    event.shaped('block_factorys_bosses:tall_candles', [
        'OOO',
        'O#O',
        '.#.'
    ], {
        '#': '#c:ingots/brass',
        '.': '#c:nuggets/brass',
        'O': '#minecraft:candles'
    });

    // Iron recipes
    event.shaped('block_factorys_bosses:tall_candles_cross', [
        'OOO',
        'O#O',
        '.#.'
    ], {
        '#': '#c:ingots/iron',
        '.': '#c:nuggets/iron',
        'O': '#minecraft:candles'
    });

    event.shaped('block_factorys_bosses:tall_candles', [
        'OOO',
        'O#O',
        '.#.'
    ], {
        '#': '#c:ingots/iron',
        '.': '#c:nuggets/iron',
        'O': '#minecraft:candles'
    });

    // Conversion between cross and tall candles
    event.shapeless('block_factorys_bosses:tall_candles_cross', ['block_factorys_bosses:tall_candles']);

    // 8. Immersive Melodies: Brass instead of Copper for Triangle & Trumpet
    event.remove({ id: 'immersive_melodies:triangle' });
    event.shaped('immersive_melodies:triangle', [
        ' B ',
        'B B',
        'BBB'
    ], {
        B: 'create:brass_ingot'
    });

    event.remove({ id: 'immersive_melodies:trumpet' });
    event.shaped('immersive_melodies:trumpet', [
        'IBB',
        ' IB'
    ], {
        I: 'minecraft:iron_ingot',
        B: 'create:brass_ingot'
    });

    // 9. Create: Crushing Wheel shaped crafting (8 andesite alloy around 1 andesite casing)
    event.remove({ output: 'create:crushing_wheel' });
    event.shaped('create:crushing_wheel', [
        'AAA',
        'ACA',
        'AAA'
    ], {
        A: 'create:andesite_alloy',
        C: 'create:andesite_casing'
    });

    // 10. Barbute: Replace magistuarmory:barbute in inputs/outputs, and add Overgeared forging for knightsheraldry:barbute
    event.replaceInput({ input: 'magistuarmory:barbute' }, 'magistuarmory:barbute', 'knightsheraldry:barbute');
    event.replaceInput({}, 'magistuarmory:barbute', 'knightsheraldry:barbute');
    event.replaceOutput({ output: 'magistuarmory:barbute' }, 'magistuarmory:barbute', 'knightsheraldry:barbute');
    event.replaceOutput({}, 'magistuarmory:barbute', 'knightsheraldry:barbute');

    event.remove({ output: 'knightsheraldry:barbute' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 7,
        has_quality: true,
        key: {
            'I': {
                item: 'overgeared:heated_steel_ingot'
            },
            'P': {
                item: 'overgeared:steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            '   ',
            'III',
            'P P'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:barbute'
        },
        show_notification: true
    });

    // 11. Cuirassier Helmet -> Burgonet: Replace in all inputs and outputs, add Overgeared forging
    event.replaceInput({ input: 'magistuarmory:cuirassier_helmet' }, 'magistuarmory:cuirassier_helmet', 'knightsheraldry:burgonet');
    event.replaceInput({}, 'magistuarmory:cuirassier_helmet', 'knightsheraldry:burgonet');
    event.replaceOutput({ output: 'magistuarmory:cuirassier_helmet' }, 'magistuarmory:cuirassier_helmet', 'knightsheraldry:burgonet');
    event.replaceOutput({}, 'magistuarmory:cuirassier_helmet', 'knightsheraldry:burgonet');

    event.remove({ output: 'knightsheraldry:burgonet' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 7,
        has_quality: true,
        key: {
            'I': {
                item: 'overgeared:heated_steel_ingot'
            },
            'P': {
                item: 'overgeared:steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            '   ',
            'PIP',
            'P P'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:burgonet'
        },
        show_notification: true
    });

    // 12. Kettlehat -> Kettle Helm: Replace in all inputs and outputs, add Overgeared forging
    event.replaceInput({ input: 'magistuarmory:kettlehat' }, 'magistuarmory:kettlehat', 'knightsheraldry:kettle_helm');
    event.replaceInput({}, 'magistuarmory:kettlehat', 'knightsheraldry:kettle_helm');
    event.replaceOutput({ output: 'magistuarmory:kettlehat' }, 'magistuarmory:kettlehat', 'knightsheraldry:kettle_helm');
    event.replaceOutput({}, 'magistuarmory:kettlehat', 'knightsheraldry:kettle_helm');

    event.remove({ output: 'knightsheraldry:kettle_helm' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 7,
        has_quality: true,
        key: {
            'C': {
                item: 'magistuarmory:steel_chainmail'
            },
            'I': {
                item: 'overgeared:heated_steel_ingot'
            },
            'P': {
                item: 'overgeared:steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'III',
            'P P',
            'CCC'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:kettle_helm'
        },
        show_notification: true
    });

    // 13. Norman Helmet -> Nasal Helm: Replace in all inputs and outputs, add Overgeared forging
    event.replaceInput({ input: 'magistuarmory:norman_helmet' }, 'magistuarmory:norman_helmet', 'knightsheraldry:nasal_helm');
    event.replaceInput({}, 'magistuarmory:norman_helmet', 'knightsheraldry:nasal_helm');
    event.replaceOutput({ output: 'magistuarmory:norman_helmet' }, 'magistuarmory:norman_helmet', 'knightsheraldry:nasal_helm');
    event.replaceOutput({}, 'magistuarmory:norman_helmet', 'knightsheraldry:nasal_helm');

    event.remove({ output: 'knightsheraldry:nasal_helm' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 7,
        has_quality: true,
        key: {
            'C': {
                item: 'magistuarmory:steel_chainmail'
            },
            'I': {
                item: 'overgeared:heated_steel_ingot'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'III',
            'I I',
            'CCC'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:nasal_helm'
        },
        show_notification: true
    });

    // 14. Bascinet -> Bascinet: Replace in all inputs and outputs, add Overgeared forging
    event.replaceInput({ input: 'magistuarmory:bascinet' }, 'magistuarmory:bascinet', 'knightsheraldry:bascinet');
    event.replaceInput({}, 'magistuarmory:bascinet', 'knightsheraldry:bascinet');
    event.replaceOutput({ output: 'magistuarmory:bascinet' }, 'magistuarmory:bascinet', 'knightsheraldry:bascinet');
    event.replaceOutput({}, 'magistuarmory:bascinet', 'knightsheraldry:bascinet');

    event.remove({ output: 'knightsheraldry:bascinet' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 4,
        has_quality: true,
        key: {
            'N': {
                item: 'knightsheraldry:nasal_helm'
            },
            'P': {
                item: 'overgeared:steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            '   ',
            'PNP',
            '   '
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:bascinet'
        },
        show_notification: true
    });

    // 15. Viking Helm: Overgeared forging craft (3 overgeared:steel_plate on top, 2 magistuarmory:leather_strip below on sides, 4 hits)
    event.remove({ output: 'knightsheraldry:viking_helm' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 4,
        has_quality: true,
        key: {
            'P': {
                item: 'overgeared:steel_plate'
            },
            'L': {
                item: 'magistuarmory:leather_strip'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'PPP',
            'L L'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:viking_helm'
        },
        show_notification: true
    });

    // 16a. Leather Armor -> Knights & Heraldry Quilted/Gambeson Armor: Replace in all inputs and outputs
    event.replaceInput({ input: 'minecraft:leather_helmet' }, 'minecraft:leather_helmet', 'knightsheraldry:quilted_coif');
    event.replaceInput({}, 'minecraft:leather_helmet', 'knightsheraldry:quilted_coif');
    event.replaceOutput({ output: 'minecraft:leather_helmet' }, 'minecraft:leather_helmet', Item.of(KH_QUILTED_COIF));
    event.replaceOutput({}, 'minecraft:leather_helmet', Item.of(KH_QUILTED_COIF));

    event.replaceInput({ input: 'minecraft:leather_chestplate' }, 'minecraft:leather_chestplate', 'knightsheraldry:gambeson');
    event.replaceInput({}, 'minecraft:leather_chestplate', 'knightsheraldry:gambeson');
    event.replaceOutput({ output: 'minecraft:leather_chestplate' }, 'minecraft:leather_chestplate', Item.of(KH_GAMBESON));
    event.replaceOutput({}, 'minecraft:leather_chestplate', Item.of(KH_GAMBESON));

    event.replaceInput({ input: 'minecraft:leather_leggings' }, 'minecraft:leather_leggings', 'knightsheraldry:gambeson_breeches');
    event.replaceInput({}, 'minecraft:leather_leggings', 'knightsheraldry:gambeson_breeches');
    event.replaceOutput({ output: 'minecraft:leather_leggings' }, 'minecraft:leather_leggings', Item.of(KH_GAMBESON_BREECHES));
    event.replaceOutput({}, 'minecraft:leather_leggings', Item.of(KH_GAMBESON_BREECHES));

    event.replaceInput({ input: 'minecraft:leather_boots' }, 'minecraft:leather_boots', 'knightsheraldry:gambeson_boots');
    event.replaceInput({}, 'minecraft:leather_boots', 'knightsheraldry:gambeson_boots');
    event.replaceOutput({ output: 'minecraft:leather_boots' }, 'minecraft:leather_boots', Item.of(KH_GAMBESON_BOOTS));
    event.replaceOutput({}, 'minecraft:leather_boots', Item.of(KH_GAMBESON_BOOTS));

    // Crafting table recipes for Knights & Heraldry Quilted/Gambeson armor (with attribute modifiers)
    event.remove({ output: 'knightsheraldry:quilted_coif' });
    event.shaped(Item.of(KH_QUILTED_COIF), [
        'LLL',
        'LWL',
        'S S'
    ], {
        L: 'minecraft:leather',
        W: '#minecraft:wool',
        S: 'minecraft:string'
    });

    event.remove({ output: 'knightsheraldry:gambeson' });
    event.shaped(Item.of(KH_GAMBESON), [
        'L L',
        'LWL',
        'LLL'
    ], {
        L: 'minecraft:leather',
        W: '#minecraft:wool'
    });

    event.remove({ output: 'knightsheraldry:gambeson_breeches' });
    event.shaped(Item.of(KH_GAMBESON_BREECHES), [
        'LWL',
        'L L',
        'L L'
    ], {
        L: 'minecraft:leather',
        W: '#minecraft:wool'
    });

    event.remove({ output: 'knightsheraldry:gambeson_boots' });
    event.shaped(Item.of(KH_GAMBESON_BOOTS), [
        'SWS',
        'L L'
    ], {
        L: 'minecraft:leather',
        W: '#minecraft:wool',
        S: 'minecraft:string'
    });

    // 16b. Chainmail Armor -> Knights & Heraldry Mail Armor: Replace in all inputs and outputs
    ['magistuarmory:chainmail_helmet', 'minecraft:chainmail_helmet'].forEach(helm => {
        event.replaceInput({ input: helm }, helm, 'knightsheraldry:mail_coif');
        event.replaceInput({}, helm, 'knightsheraldry:mail_coif');
        event.replaceOutput({ output: helm }, helm, Item.of(KH_MAIL_COIF));
        event.replaceOutput({}, helm, Item.of(KH_MAIL_COIF));
    });

    ['magistuarmory:chainmail_chestplate', 'minecraft:chainmail_chestplate'].forEach(chest => {
        event.replaceInput({ input: chest }, chest, 'knightsheraldry:hauberk');
        event.replaceInput({}, chest, 'knightsheraldry:hauberk');
        event.replaceOutput({ output: chest }, chest, Item.of(KH_HAUBERK));
        event.replaceOutput({}, chest, Item.of(KH_HAUBERK));
    });

    ['magistuarmory:chainmail_leggings', 'minecraft:chainmail_leggings'].forEach(legs => {
        event.replaceInput({ input: legs }, legs, 'knightsheraldry:mail_breeches');
        event.replaceInput({}, legs, 'knightsheraldry:mail_breeches');
        event.replaceOutput({ output: legs }, legs, Item.of(KH_MAIL_BREECHES));
        event.replaceOutput({}, legs, Item.of(KH_MAIL_BREECHES));
    });

    ['magistuarmory:chainmail_boots', 'minecraft:chainmail_boots'].forEach(boots => {
        event.replaceInput({ input: boots }, boots, 'knightsheraldry:mail_boots');
        event.replaceInput({}, boots, 'knightsheraldry:mail_boots');
        event.replaceOutput({ output: boots }, boots, Item.of(KH_MAIL_BOOTS));
        event.replaceOutput({}, boots, Item.of(KH_MAIL_BOOTS));
    });

    // Explicit crafting table recipes for Knights & Heraldry mail armor (with attribute modifiers)
    event.remove({ output: 'knightsheraldry:mail_coif' });
    event.shaped(Item.of(KH_MAIL_COIF), [
        'CCC',
        'C C'
    ], {
        C: 'magistuarmory:steel_chainmail'
    });

    event.remove({ output: 'knightsheraldry:hauberk' });
    event.shaped(Item.of(KH_HAUBERK), [
        'C C',
        'CCC',
        'CCC'
    ], {
        C: 'magistuarmory:steel_chainmail'
    });

    event.remove({ output: 'knightsheraldry:mail_breeches' });
    event.shaped(Item.of(KH_MAIL_BREECHES), [
        'CCC',
        'C C',
        'C C'
    ], {
        C: 'magistuarmory:steel_chainmail'
    });

    event.remove({ output: 'knightsheraldry:mail_boots' });
    event.shaped(Item.of(KH_MAIL_BOOTS), [
        'S S',
        'L L'
    ], {
        S: 'magistuarmory:leather_strip',
        L: 'minecraft:leather'
    });

    // 17. Visorless Sallet: Overgeared forging craft (NPN top, P P sides, 7 hits)
    event.remove({ output: 'knightsheraldry:visorless_sallet' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 7,
        has_quality: true,
        key: {
            'N': {
                item: 'overgeared:steel_nugget'
            },
            'P': {
                item: 'overgeared:steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'NPN',
            'P P'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:visorless_sallet'
        },
        show_notification: true
    });

    // 18. Sallet (with visor): Overgeared forging craft (visorless_sallet top, row of small steel plates below, 5 hits)
    event.remove({ output: 'knightsheraldry:sallet' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'V': {
                item: 'knightsheraldry:visorless_sallet'
            },
            'S': {
                item: 'magistuarmory:small_steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' V ',
            'SSS'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:sallet'
        },
        show_notification: true
    });

    // 19. Morion: Overgeared forging craft (small_steel_plate above kettle_helm, 7 hits)
    event.remove({ output: 'knightsheraldry:morion' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 7,
        has_quality: true,
        key: {
            'S': {
                item: 'magistuarmory:small_steel_plate'
            },
            'K': {
                item: 'knightsheraldry:kettle_helm'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' S ',
            ' K '
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:morion'
        },
        show_notification: true
    });

    // 20. Visored Barbute: Overgeared forging craft (barbute above row of small_steel_plate, 5 hits)
    event.remove({ output: 'knightsheraldry:visored_barbute' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'B': {
                item: 'knightsheraldry:barbute'
            },
            'S': {
                item: 'magistuarmory:small_steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' B ',
            'SSS'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:visored_barbute'
        },
        show_notification: true
    });

    // 21. Visored Bascinet: Overgeared forging craft (bascinet above row of small_steel_plate, 5 hits)
    event.remove({ output: 'knightsheraldry:visored_bascinet' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'B': {
                item: 'knightsheraldry:bascinet'
            },
            'S': {
                item: 'magistuarmory:small_steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' B ',
            'SSS'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:visored_bascinet'
        },
        show_notification: true
    });

    // 22. Burgonet Falling Buffe: Overgeared forging craft (burgonet above row of small_steel_plate, 5 hits)
    event.remove({ output: 'knightsheraldry:burgonet_falling_buffe' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'B': {
                item: 'knightsheraldry:burgonet'
            },
            'S': {
                item: 'magistuarmory:small_steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' B ',
            'SSS'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:burgonet_falling_buffe'
        },
        show_notification: true
    });

    // 23. Black Sallet: Overgeared forging craft (visorless_sallet above row of small_steel_plate, steel_nugget, small_steel_plate, 5 hits)
    event.remove({ output: 'knightsheraldry:black_sallet' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'V': {
                item: 'knightsheraldry:visorless_sallet'
            },
            'S': {
                item: 'magistuarmory:small_steel_plate'
            },
            'N': {
                item: 'overgeared:steel_nugget'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' V ',
            'SNS'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:black_sallet'
        },
        show_notification: true
    });

    // 24. Visored Morion: Overgeared forging craft (morion above row of small_steel_plate, 5 hits)
    event.remove({ output: 'knightsheraldry:visored_morion' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'M': {
                item: 'knightsheraldry:morion'
            },
            'S': {
                item: 'magistuarmory:small_steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' M ',
            'SSS'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:visored_morion'
        },
        show_notification: true
    });

    // 25. Armet: Replace magistuarmory:armet in inputs/outputs, and add Overgeared forging for knightsheraldry:armet
    event.replaceInput({ input: 'magistuarmory:armet' }, 'magistuarmory:armet', 'knightsheraldry:armet');
    event.replaceInput({}, 'magistuarmory:armet', 'knightsheraldry:armet');
    event.replaceOutput({ output: 'magistuarmory:armet' }, 'magistuarmory:armet', 'knightsheraldry:armet');
    event.replaceOutput({}, 'magistuarmory:armet', 'knightsheraldry:armet');

    event.remove({ output: 'knightsheraldry:armet' });
    event.remove({ output: 'magistuarmory:armet' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'B': {
                item: 'knightsheraldry:barbute'
            },
            'P': {
                item: 'overgeared:steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            '   ',
            'PBP',
            ' P '
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:armet'
        },
        show_notification: true
    });

    // 26. Houndskull: Overgeared forging craft (like armet, but middle plate on top, 5 hits)
    event.remove({ output: 'knightsheraldry:houndskull' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'B': {
                item: 'knightsheraldry:barbute'
            },
            'P': {
                item: 'overgeared:steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' P ',
            'PBP',
            '   '
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:houndskull'
        },
        show_notification: true
    });

    // 27. Great Helm: Overgeared forging craft (like visored_barbute, but middle plate is steel_plate, 5 hits)
    event.remove({ output: 'knightsheraldry:great_helm' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'B': {
                item: 'knightsheraldry:barbute'
            },
            'S': {
                item: 'magistuarmory:small_steel_plate'
            },
            'P': {
                item: 'overgeared:steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' B ',
            'SPS'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:great_helm'
        },
        show_notification: true
    });

    // 28. Cage: Overgeared forging craft (like great_helm, but iron_bars in middle, 5 hits)
    event.remove({ output: 'knightsheraldry:cage' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'B': {
                item: 'knightsheraldry:barbute'
            },
            'S': {
                item: 'magistuarmory:small_steel_plate'
            },
            'I': {
                item: 'minecraft:iron_bars'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' B ',
            'SIS'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:cage'
        },
        show_notification: true
    });

    // 29. Great Helm 2: Overgeared forging craft (great_helm at center of gold_nugget cross, 5 hits)
    event.remove({ output: 'knightsheraldry:great_helm_2' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'H': {
                item: 'knightsheraldry:great_helm'
            },
            'N': {
                item: 'minecraft:gold_nugget'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' N ',
            'NHN',
            ' N '
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:great_helm_2'
        },
        show_notification: true
    });

    // 30. Close Helm: Overgeared forging craft (burgonet above small_steel_plate, steel_nugget, small_steel_plate, 5 hits)
    event.remove({ output: 'knightsheraldry:close_helm' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'B': {
                item: 'knightsheraldry:burgonet'
            },
            'S': {
                item: 'magistuarmory:small_steel_plate'
            },
            'N': {
                item: 'overgeared:steel_nugget'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' B ',
            'SNS'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:close_helm'
        },
        show_notification: true
    });

    // 31. Reinforced/Advanced Helmets (Bevors, Great Armet, Great Bascinet, Great Houndskull, Savoyard, Frogmouth)
    // Pattern: Row 1 = steel_nugget, base_helmet, steel_nugget; Row 2 = steel_plate, steel_plate, steel_plate
    const ADVANCED_HELMET_PAIRS = [
        ['knightsheraldry:sallet', 'knightsheraldry:sallet_bevor'],
        ['knightsheraldry:black_sallet', 'knightsheraldry:black_sallet_bevor'],
        ['knightsheraldry:armet', 'knightsheraldry:great_armet'],
        ['knightsheraldry:visored_bascinet', 'knightsheraldry:great_bascinet'],
        ['knightsheraldry:houndskull', 'knightsheraldry:great_houndskul_bascinet'],
        ['knightsheraldry:burgonet_falling_buffe', 'knightsheraldry:savoyard'],
        ['knightsheraldry:great_helm', 'knightsheraldry:frogmouth']
    ];

    ADVANCED_HELMET_PAIRS.forEach(([baseHelm, resultHelm]) => {
        event.remove({ output: resultHelm });
        event.custom({
            type: 'overgeared:forging',
            category: 'armor',
            hammering: 5,
            has_quality: true,
            key: {
                'N': {
                    item: 'overgeared:steel_nugget'
                },
                'H': {
                    item: baseHelm
                },
                'P': {
                    item: 'overgeared:steel_plate'
                }
            },
            need_quenching: false,
            needs_minigame: true,
            pattern: [
                'NHN',
                'PPP'
            ],
            result: {
                count: 1,
                id: resultHelm
            },
            show_notification: true
        });
    });

    // 32. Chaperon & Gilded Chaperon (Crafting Table)
    event.remove({ output: 'knightsheraldry:chaperon' });
    event.shaped('knightsheraldry:chaperon', [
        'WWW',
        'W L'
    ], {
        W: '#minecraft:wool',
        L: 'magistuarmory:leather_strip'
    });
    event.shaped('knightsheraldry:chaperon', [
        'WWW',
        'L W'
    ], {
        W: '#minecraft:wool',
        L: 'magistuarmory:leather_strip'
    });
    event.shaped('knightsheraldry:chaperon', [
        'WWW',
        'WL '
    ], {
        W: '#minecraft:wool',
        L: 'magistuarmory:leather_strip'
    });
    event.shaped('knightsheraldry:chaperon', [
        'WWW',
        ' LW'
    ], {
        W: '#minecraft:wool',
        L: 'magistuarmory:leather_strip'
    });
    event.shaped('knightsheraldry:chaperon', [
        'WWW',
        'LW '
    ], {
        W: '#minecraft:wool',
        L: 'magistuarmory:leather_strip'
    });
    event.shaped('knightsheraldry:chaperon', [
        'WWW',
        ' WL'
    ], {
        W: '#minecraft:wool',
        L: 'magistuarmory:leather_strip'
    });

    event.remove({ output: 'knightsheraldry:gilded_chaperon' });
    event.shaped('knightsheraldry:gilded_chaperon', [
        'NNN',
        'NCN',
        'NNN'
    ], {
        N: 'minecraft:gold_nugget',
        C: 'knightsheraldry:chaperon'
    });

    // 33. Aventail: Overgeared forging craft (row C C, second row CCC, 5 hits)
    event.remove({ output: 'knightsheraldry:aventail' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'C': {
                item: 'magistuarmory:steel_chainmail'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'C C',
            'CCC'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:aventail'
        },
        show_notification: true
    });

    // 34. Brigandine: Overgeared forging craft (like magistuarmory:brigandine_chestplate, 10 hits)
    event.remove({ output: 'knightsheraldry:brigandine' });
    event.remove({ output: 'magistuarmory:brigandine_chestplate' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 10,
        has_quality: true,
        key: {
            'E': {
                item: 'minecraft:leather'
            },
            'P': {
                item: 'overgeared:steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'E E',
            'EPE',
            'EPE'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:brigandine'
        },
        show_notification: true
    });

    // 35. Cuirasses (Overgeared forging, 10 hits):
    // - Plate Cuirass: small_steel_plate on sides in 1st row
    event.remove({ output: 'knightsheraldry:plate_cuirass' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 10,
        has_quality: true,
        key: {
            'S': {
                item: 'magistuarmory:small_steel_plate'
            },
            'P': {
                item: 'overgeared:steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'S S',
            'PPP',
            'PPP'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:plate_cuirass'
        },
        show_notification: true
    });

    // - XIIII Plate Cuirass: small_steel_plate on sides in 2nd row
    event.remove({ output: 'knightsheraldry:xiiii_plate_cuirass' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 10,
        has_quality: true,
        key: {
            'P': {
                item: 'overgeared:steel_plate'
            },
            'S': {
                item: 'magistuarmory:small_steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'P P',
            'SPS',
            'PPP'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:xiiii_plate_cuirass'
        },
        show_notification: true
    });

    // - Maximilian Cuirass: small_steel_plate on sides in 3rd row
    event.remove({ output: 'knightsheraldry:maximillian_cuirass' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 10,
        has_quality: true,
        key: {
            'P': {
                item: 'overgeared:steel_plate'
            },
            'S': {
                item: 'magistuarmory:small_steel_plate'
            }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'P P',
            'PPP',
            'SPS'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:maximillian_cuirass'
        },
        show_notification: true
    });

    // 36. Breastplate, Plackart, Spaulders, Besagews & Rim Guards (Overgeared Forging)
    // - XIIII Plate Breastplate: row 1 PSP, row 2 PPP (8 hits)
    event.remove({ output: 'knightsheraldry:xiiii_plate_breastplate' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 8,
        has_quality: true,
        key: {
            'P': { item: 'overgeared:steel_plate' },
            'S': { item: 'magistuarmory:small_steel_plate' }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'PSP',
            'PPP'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:xiiii_plate_breastplate'
        },
        show_notification: true
    });

    // - Plackart: row 1 ' S ', row 2 'SPS' (5 hits)
    event.remove({ output: 'knightsheraldry:plackart' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'S': { item: 'magistuarmory:small_steel_plate' },
            'P': { item: 'overgeared:steel_plate' }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' S ',
            'SPS'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:plackart'
        },
        show_notification: true
    });

    // - Besagews: steel_ring in center, small_steel_plate top/bottom/left/right (5 hits)
    event.remove({ output: 'knightsheraldry:besagews' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'S': { item: 'magistuarmory:small_steel_plate' },
            'R': { item: 'magistuarmory:steel_ring' }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            ' S ',
            'SRS',
            ' S '
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:besagews'
        },
        show_notification: true
    });

    // - Rim Guards: row 1 small_steel_plate, row 2 three small_steel_plates (5 hits)
    event.remove({ output: 'knightsheraldry:rim_guards' });
    [
        [' S ', 'SSS'],
        ['S  ', 'SSS'],
        ['  S', 'SSS']
    ].forEach(pat => {
        event.custom({
            type: 'overgeared:forging',
            category: 'armor',
            hammering: 5,
            has_quality: true,
            key: {
                'S': { item: 'magistuarmory:small_steel_plate' }
            },
            need_quenching: false,
            needs_minigame: true,
            pattern: pat,
            result: {
                count: 1,
                id: 'knightsheraldry:rim_guards'
            },
            show_notification: true
        });
    });

    // - Mail Spaulders: row 1 CCC, row 2 steel_chainmail and leather_strip (mirrored) (5 hits)
    event.remove({ output: 'knightsheraldry:mail_spaulders' });
    [
        ['CCC', 'CL '],
        ['CCC', ' LC']
    ].forEach(pat => {
        event.custom({
            type: 'overgeared:forging',
            category: 'armor',
            hammering: 5,
            has_quality: true,
            key: {
                'C': { item: 'magistuarmory:steel_chainmail' },
                'L': { item: 'magistuarmory:leather_strip' }
            },
            need_quenching: false,
            needs_minigame: true,
            pattern: pat,
            result: {
                count: 1,
                id: 'knightsheraldry:mail_spaulders'
            },
            show_notification: true
        });
    });

    // - Brigandine Spaulders: row 1 LLL, row 2 steel_plate in middle, leather_strip on side (mirrored) (5 hits)
    event.remove({ output: 'knightsheraldry:brigandine_spaulders' });
    [
        ['LLL', 'LP '],
        ['LLL', ' PL']
    ].forEach(pat => {
        event.custom({
            type: 'overgeared:forging',
            category: 'armor',
            hammering: 5,
            has_quality: true,
            key: {
                'L': { item: 'magistuarmory:leather_strip' },
                'P': { item: 'overgeared:steel_plate' }
            },
            need_quenching: false,
            needs_minigame: true,
            pattern: pat,
            result: {
                count: 1,
                id: 'knightsheraldry:brigandine_spaulders'
            },
            show_notification: true
        });
    });

    // - Plate Spaulders: row 1 PPP, row 2 steel_plate in middle, leather_strip on side (mirrored) (5 hits)
    event.remove({ output: 'knightsheraldry:plate_spaulders' });
    [
        ['PPP', 'LP '],
        ['PPP', ' PL']
    ].forEach(pat => {
        event.custom({
            type: 'overgeared:forging',
            category: 'armor',
            hammering: 5,
            has_quality: true,
            key: {
                'P': { item: 'overgeared:steel_plate' },
                'L': { item: 'magistuarmory:leather_strip' }
            },
            need_quenching: false,
            needs_minigame: true,
            pattern: pat,
            result: {
                count: 1,
                id: 'knightsheraldry:plate_spaulders'
            },
            show_notification: true
        });
    });

    // - Spaulders with Besagews (mail, brigandine, plate + besagews, 5 hits)
    const SPAULDERS_BESAGEWS_PAIRS = [
        ['knightsheraldry:mail_spaulders', 'knightsheraldry:mail_spaulders_besagews'],
        ['knightsheraldry:brigandine_spaulders', 'knightsheraldry:brigandine_spaulders_besagews'],
        ['knightsheraldry:plate_spaulders', 'knightsheraldry:plate_spaulders_besagews']
    ];
    SPAULDERS_BESAGEWS_PAIRS.forEach(([baseSpaulder, resultSpaulder]) => {
        event.remove({ output: resultSpaulder });
        [
            ['SB'],
            ['BS'],
            ['S', 'B'],
            ['B', 'S']
        ].forEach(pat => {
            event.custom({
                type: 'overgeared:forging',
                category: 'armor',
                hammering: 5,
                has_quality: true,
                key: {
                    'S': { item: baseSpaulder },
                    'B': { item: 'knightsheraldry:besagews' }
                },
                need_quenching: false,
                needs_minigame: true,
                pattern: pat,
                result: {
                    count: 1,
                    id: resultSpaulder
                },
                show_notification: true
            });
        });
    });

    // - Plate Spaulders Rimmed: plate_spaulders + rim_guards (5 hits)
    event.remove({ output: 'knightsheraldry:plate_spaulders_rimmed' });
    [
        ['SR'],
        ['RS'],
        ['S', 'R'],
        ['R', 'S']
    ].forEach(pat => {
        event.custom({
            type: 'overgeared:forging',
            category: 'armor',
            hammering: 5,
            has_quality: true,
            key: {
                'S': { item: 'knightsheraldry:plate_spaulders' },
                'R': { item: 'knightsheraldry:rim_guards' }
            },
            need_quenching: false,
            needs_minigame: true,
            pattern: pat,
            result: {
                count: 1,
                id: 'knightsheraldry:plate_spaulders_rimmed'
            },
            show_notification: true
        });
    });

    // - Plate Spaulders Besagews Rimmed:
    // 1) plate_spaulders_rimmed + besagews (5 hits)
    // 2) plate_spaulders_besagews + rim_guards (5 hits)
    // 3) plate_spaulders + rim_guards + besagews (5 hits)
    event.remove({ output: 'knightsheraldry:plate_spaulders_besagews_rimmed' });

    // Method 1: plate_spaulders_rimmed + besagews
    [
        ['RB'],
        ['BR'],
        ['R', 'B'],
        ['B', 'R']
    ].forEach(pat => {
        event.custom({
            type: 'overgeared:forging',
            category: 'armor',
            hammering: 5,
            has_quality: true,
            key: {
                'R': { item: 'knightsheraldry:plate_spaulders_rimmed' },
                'B': { item: 'knightsheraldry:besagews' }
            },
            need_quenching: false,
            needs_minigame: true,
            pattern: pat,
            result: {
                count: 1,
                id: 'knightsheraldry:plate_spaulders_besagews_rimmed'
            },
            show_notification: true
        });
    });

    // Method 2: plate_spaulders_besagews + rim_guards
    [
        ['BM'],
        ['MB'],
        ['B', 'M'],
        ['M', 'B']
    ].forEach(pat => {
        event.custom({
            type: 'overgeared:forging',
            category: 'armor',
            hammering: 5,
            has_quality: true,
            key: {
                'B': { item: 'knightsheraldry:plate_spaulders_besagews' },
                'M': { item: 'knightsheraldry:rim_guards' }
            },
            need_quenching: false,
            needs_minigame: true,
            pattern: pat,
            result: {
                count: 1,
                id: 'knightsheraldry:plate_spaulders_besagews_rimmed'
            },
            show_notification: true
        });
    });

    // Method 3: plate_spaulders + besagews + rim_guards
    [
        ['SBR'],
        ['SRB'],
        ['BSR'],
        ['RSB'],
        [' S ', 'B R'],
        [' S ', 'R B'],
        ['B R', ' S '],
        ['R B', ' S '],
        ['S', 'B', 'R'],
        ['S', 'R', 'B']
    ].forEach(pat => {
        event.custom({
            type: 'overgeared:forging',
            category: 'armor',
            hammering: 5,
            has_quality: true,
            key: {
                'S': { item: 'knightsheraldry:plate_spaulders' },
                'B': { item: 'knightsheraldry:besagews' },
                'R': { item: 'knightsheraldry:rim_guards' }
            },
            need_quenching: false,
            needs_minigame: true,
            pattern: pat,
            result: {
                count: 1,
                id: 'knightsheraldry:plate_spaulders_besagews_rimmed'
            },
            show_notification: true
        });
    });

    // 37. Gloves, Harnesses, Cuisses, Greaves & Sabatons
    // - Leather Gloves (Crafting table)
    event.remove({ output: 'knightsheraldry:leather_gloves' });
    event.shaped('knightsheraldry:leather_gloves', [
        'L L',
        'S S'
    ], {
        L: 'minecraft:leather',
        S: 'magistuarmory:leather_strip'
    });

    // - Mail Gloves: Overgeared forging (4 hits)
    event.remove({ output: 'knightsheraldry:mail_gloves' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 4,
        has_quality: true,
        key: {
            'C': { item: 'magistuarmory:steel_chainmail' },
            'G': { item: 'knightsheraldry:leather_gloves' }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'C C',
            ' G '
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:mail_gloves'
        },
        show_notification: true
    });

    // - Gauntlet: Overgeared forging (5 hits)
    event.remove({ output: 'knightsheraldry:gauntlet' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'S': { item: 'magistuarmory:small_steel_plate' },
            'P': { item: 'overgeared:steel_plate' },
            'G': { item: 'knightsheraldry:mail_gloves' }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'S S',
            ' P ',
            ' G '
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:gauntlet'
        },
        show_notification: true
    });

    // - Brigandine Harness: Overgeared forging (6 hits)
    event.remove({ output: 'knightsheraldry:brigandine_harness' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 6,
        has_quality: true,
        key: {
            'L': { item: 'minecraft:leather' },
            'S': { item: 'magistuarmory:small_steel_plate' },
            'T': { item: 'magistuarmory:leather_strip' }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'L L',
            'S S',
            'T T'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:brigandine_harness'
        },
        show_notification: true
    });

    // - Plate Harness: Overgeared forging (7 hits)
    event.remove({ output: 'knightsheraldry:plate_harness' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 7,
        has_quality: true,
        key: {
            'P': { item: 'overgeared:steel_plate' },
            'S': { item: 'magistuarmory:small_steel_plate' },
            'T': { item: 'magistuarmory:leather_strip' }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'P P',
            'S S',
            'T T'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:plate_harness'
        },
        show_notification: true
    });

    // - Brigandine Cuisses: Overgeared forging (6 hits)
    event.remove({ output: 'knightsheraldry:brigandine_cuisses' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 6,
        has_quality: true,
        key: {
            'L': { item: 'minecraft:leather' },
            'S': { item: 'magistuarmory:small_steel_plate' }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'L L',
            'S S',
            'L L'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:brigandine_cuisses'
        },
        show_notification: true
    });

    // - Plate Cuisses: Overgeared forging (7 hits)
    event.remove({ output: 'knightsheraldry:plate_cuisses' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 7,
        has_quality: true,
        key: {
            'P': { item: 'overgeared:steel_plate' },
            'S': { item: 'magistuarmory:small_steel_plate' }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'P P',
            'P P',
            'S S'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:plate_cuisses'
        },
        show_notification: true
    });

    // - Greaves: Overgeared forging (6 hits)
    event.remove({ output: 'knightsheraldry:greaves' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 6,
        has_quality: true,
        key: {
            'S': { item: 'magistuarmory:small_steel_plate' },
            'P': { item: 'overgeared:steel_plate' },
            'T': { item: 'magistuarmory:leather_strip' }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'S S',
            'P P',
            'T T'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:greaves'
        },
        show_notification: true
    });

    // - Sabatons: Overgeared forging (5 hits)
    event.remove({ output: 'knightsheraldry:sabatons' });
    event.custom({
        type: 'overgeared:forging',
        category: 'armor',
        hammering: 5,
        has_quality: true,
        key: {
            'S': { item: 'magistuarmory:small_steel_plate' },
            'T': { item: 'magistuarmory:leather_strip' }
        },
        need_quenching: false,
        needs_minigame: true,
        pattern: [
            'S S',
            'S S',
            'T T'
        ],
        result: {
            count: 1,
            id: 'knightsheraldry:sabatons'
        },
        show_notification: true
    });

    // 38. Darkened Armor: Overgeared Alloy Smelting (1 base armor + 3 honeycombs)
    const DARK_ARMOR_PAIRS = [
        ['knightsheraldry:aragonese_sallet', 'knightsheraldry:dark_aragonese_sallet'],
        ['knightsheraldry:armet', 'knightsheraldry:dark_armet'],
        ['knightsheraldry:armet_2', 'knightsheraldry:dark_armet_2'],
        ['knightsheraldry:barbute', 'knightsheraldry:dark_barbute'],
        ['knightsheraldry:bascinet', 'knightsheraldry:dark_bascinet'],
        ['knightsheraldry:black_sallet', 'knightsheraldry:dark_black_sallet'],
        ['knightsheraldry:black_sallet_bevor', 'knightsheraldry:dark_black_sallet_bevor'],
        ['knightsheraldry:brigandine', 'knightsheraldry:dark_brigandine'],
        ['knightsheraldry:brigandine_cuisses', 'knightsheraldry:dark_brigandine_cuisses'],
        ['knightsheraldry:brigandine_harness', 'knightsheraldry:dark_brigandine_harness'],
        ['knightsheraldry:brigandine_spaulders', 'knightsheraldry:dark_brigandine_spaulders'],
        ['knightsheraldry:brigandine_spaulders_besagews', 'knightsheraldry:dark_brigandine_spaulders_besagews'],
        ['knightsheraldry:burgonet', 'knightsheraldry:dark_burgonet'],
        ['knightsheraldry:burgonet_falling_buffe', 'knightsheraldry:dark_burgonet_falling_buffe'],
        ['knightsheraldry:cage', 'knightsheraldry:dark_cage'],
        ['knightsheraldry:close_helm', 'knightsheraldry:dark_close_helm'],
        ['knightsheraldry:frogmouth', 'knightsheraldry:dark_frogmouth'],
        ['knightsheraldry:gauntlet', 'knightsheraldry:dark_gauntlet'],
        ['knightsheraldry:great_armet', 'knightsheraldry:dark_great_armet'],
        ['knightsheraldry:great_armet_2', 'knightsheraldry:dark_great_armet_2'],
        ['knightsheraldry:great_bascinet', 'knightsheraldry:dark_great_bascinet'],
        ['knightsheraldry:great_helm', 'knightsheraldry:dark_great_helm'],
        ['knightsheraldry:great_helm_2', 'knightsheraldry:dark_great_helm_2'],
        ['knightsheraldry:great_houndskul_bascinet', 'knightsheraldry:dark_great_houndskul_bascinet'],
        ['knightsheraldry:greaves', 'knightsheraldry:dark_greaves'],
        ['knightsheraldry:houndskull', 'knightsheraldry:dark_houndskull'],
        ['knightsheraldry:kettle_helm', 'knightsheraldry:dark_kettle_helm'],
        ['knightsheraldry:maximillian_cuirass', 'knightsheraldry:dark_maximillian_cuirass'],
        ['knightsheraldry:maximillian_helmet', 'knightsheraldry:dark_maximillian_helmet'],
        ['knightsheraldry:morion', 'knightsheraldry:dark_morion'],
        ['knightsheraldry:nasal_helm', 'knightsheraldry:dark_nasal_helm'],
        ['knightsheraldry:plackart', 'knightsheraldry:dark_plackart'],
        ['knightsheraldry:plate_cuirass', 'knightsheraldry:dark_plate_cuirass'],
        ['knightsheraldry:plate_cuisses', 'knightsheraldry:dark_plate_cuisses'],
        ['knightsheraldry:plate_harness', 'knightsheraldry:dark_plate_harness'],
        ['knightsheraldry:plate_spaulders', 'knightsheraldry:dark_plate_spaulders'],
        ['knightsheraldry:plate_spaulders_besagews', 'knightsheraldry:dark_plate_spaulders_besagews'],
        ['knightsheraldry:plate_spaulders_besagews_rimmed', 'knightsheraldry:dark_plate_spaulders_besagews_rimmed'],
        ['knightsheraldry:plate_spaulders_rimmed', 'knightsheraldry:dark_plate_spaulders_rimmed'],
        ['knightsheraldry:sabatons', 'knightsheraldry:dark_sabatons'],
        ['knightsheraldry:sallet', 'knightsheraldry:dark_sallet'],
        ['knightsheraldry:sallet_bevor', 'knightsheraldry:dark_sallet_bevor'],
        ['knightsheraldry:savoyard', 'knightsheraldry:dark_savoyard'],
        ['knightsheraldry:tassets', 'knightsheraldry:dark_tassets'],
        ['knightsheraldry:viking_helm', 'knightsheraldry:dark_viking_helm'],
        ['knightsheraldry:visored_barbute', 'knightsheraldry:dark_visored_barbute'],
        ['knightsheraldry:visored_bascinet', 'knightsheraldry:dark_visored_bascinet'],
        ['knightsheraldry:visored_morion', 'knightsheraldry:dark_visored_morion'],
        ['knightsheraldry:visorless_sallet', 'knightsheraldry:dark_visorless_sallet'],
        ['knightsheraldry:xiiii_plate_breastplate', 'knightsheraldry:dark_xiiii_plate_breastplate'],
        ['knightsheraldry:xiiii_plate_cuirass', 'knightsheraldry:dark_xiiii_plate_cuirass']
    ];

    DARK_ARMOR_PAIRS.forEach(([baseItem, darkItem]) => {
        event.remove({ output: darkItem });
        event.custom({
            type: 'overgeared:alloy_smelting',
            category: 'misc',
            cookingtime: 200,
            experience: 0.5,
            group: 'misc',
            ingredients: [
                { item: baseItem },
                { item: 'minecraft:honeycomb' },
                { item: 'minecraft:honeycomb' },
                { item: 'minecraft:honeycomb' }
            ],
            result: {
                count: 1,
                id: darkItem
            }
        });
    });

    // 33. Golden Armor: Overgeared Alloy Smelting (1 base armor + 3 gold ingots)
    const GOLDEN_ARMOR_PAIRS = [
        ['knightsheraldry:aragonese_sallet', 'knightsheraldry:golden_aragonese_sallet'],
        ['knightsheraldry:armet', 'knightsheraldry:golden_armet'],
        ['knightsheraldry:armet_2', 'knightsheraldry:golden_armet_2'],
        ['knightsheraldry:barbute', 'knightsheraldry:golden_barbute'],
        ['knightsheraldry:bascinet', 'knightsheraldry:golden_bascinet'],
        ['knightsheraldry:black_sallet', 'knightsheraldry:golden_black_sallet'],
        ['knightsheraldry:black_sallet_bevor', 'knightsheraldry:golden_black_sallet_bevor'],
        ['knightsheraldry:brigandine', 'knightsheraldry:golden_brigandine'],
        ['knightsheraldry:brigandine_cuisses', 'knightsheraldry:golden_brigandine_cuisses'],
        ['knightsheraldry:brigandine_harness', 'knightsheraldry:golden_brigandine_harness'],
        ['knightsheraldry:brigandine_spaulders', 'knightsheraldry:golden_brigandine_spaulders'],
        ['knightsheraldry:brigandine_spaulders_besagews', 'knightsheraldry:golden_brigandine_spaulders_besagews'],
        ['knightsheraldry:burgonet', 'knightsheraldry:golden_burgonet'],
        ['knightsheraldry:burgonet_falling_buffe', 'knightsheraldry:golden_burgonet_falling_buffe'],
        ['knightsheraldry:cage', 'knightsheraldry:golden_cage'],
        ['knightsheraldry:close_helm', 'knightsheraldry:golden_close_helm'],
        ['knightsheraldry:frogmouth', 'knightsheraldry:golden_frogmouth'],
        ['knightsheraldry:gauntlet', 'knightsheraldry:golden_gauntlet'],
        ['knightsheraldry:great_armet', 'knightsheraldry:golden_great_armet'],
        ['knightsheraldry:great_armet_2', 'knightsheraldry:golden_great_armet_2'],
        ['knightsheraldry:great_bascinet', 'knightsheraldry:golden_great_bascinet'],
        ['knightsheraldry:great_helm', 'knightsheraldry:golden_great_helm'],
        ['knightsheraldry:great_helm_2', 'knightsheraldry:golden_great_helm_2'],
        ['knightsheraldry:great_houndskul_bascinet', 'knightsheraldry:golden_great_houndskul_bascinet'],
        ['knightsheraldry:greaves', 'knightsheraldry:golden_greaves'],
        ['knightsheraldry:houndskull', 'knightsheraldry:golden_houndskull'],
        ['knightsheraldry:kettle_helm', 'knightsheraldry:golden_kettle_helm'],
        ['knightsheraldry:mail_spaulders', 'knightsheraldry:golden_mail_spaulders'],
        ['knightsheraldry:mail_spaulders_besagews', 'knightsheraldry:golden_mail_spaulders_besagews'],
        ['knightsheraldry:maximillian_cuirass', 'knightsheraldry:golden_maximillian_cuirass'],
        ['knightsheraldry:maximillian_helmet', 'knightsheraldry:golden_maximillian_helmet'],
        ['knightsheraldry:morion', 'knightsheraldry:golden_morion'],
        ['knightsheraldry:nasal_helm', 'knightsheraldry:golden_nasal_helm'],
        ['knightsheraldry:plackart', 'knightsheraldry:golden_plackart'],
        ['knightsheraldry:plate_cuirass', 'knightsheraldry:golden_plate_cuirass'],
        ['knightsheraldry:plate_cuisses', 'knightsheraldry:golden_plate_cuisses'],
        ['knightsheraldry:plate_harness', 'knightsheraldry:golden_plate_harness'],
        ['knightsheraldry:plate_spaulders', 'knightsheraldry:golden_plate_spaulders'],
        ['knightsheraldry:plate_spaulders_besagews', 'knightsheraldry:golden_plate_spaulders_besagews'],
        ['knightsheraldry:plate_spaulders_besagews_rimmed', 'knightsheraldry:golden_plate_spaulders_besagews_rimmed'],
        ['knightsheraldry:plate_spaulders_rimmed', 'knightsheraldry:golden_plate_spaulders_rimmed'],
        ['knightsheraldry:sabatons', 'knightsheraldry:golden_sabatons'],
        ['knightsheraldry:sallet', 'knightsheraldry:golden_sallet'],
        ['knightsheraldry:sallet_bevor', 'knightsheraldry:golden_sallet_bevor'],
        ['knightsheraldry:savoyard', 'knightsheraldry:golden_savoyard'],
        ['knightsheraldry:tassets', 'knightsheraldry:golden_tassets'],
        ['knightsheraldry:viking_helm', 'knightsheraldry:golden_viking_helm'],
        ['knightsheraldry:visored_barbute', 'knightsheraldry:golden_visored_barbute'],
        ['knightsheraldry:visored_bascinet', 'knightsheraldry:golden_visored_bascinet'],
        ['knightsheraldry:visored_morion', 'knightsheraldry:golden_visored_morion'],
        ['knightsheraldry:visorless_sallet', 'knightsheraldry:golden_visorless_sallet'],
        ['knightsheraldry:xiiii_plate_breastplate', 'knightsheraldry:golden_xiiii_plate_breastplate'],
        ['knightsheraldry:xiiii_plate_cuirass', 'knightsheraldry:golden_xiiii_plate_cuirass']
    ];

    GOLDEN_ARMOR_PAIRS.forEach(([baseItem, goldenItem]) => {
        event.remove({ output: goldenItem });
        event.custom({
            type: 'overgeared:alloy_smelting',
            category: 'misc',
            cookingtime: 200,
            experience: 0.5,
            group: 'misc',
            ingredients: [
                { item: baseItem },
                { item: 'minecraft:gold_ingot' },
                { item: 'minecraft:gold_ingot' },
                { item: 'minecraft:gold_ingot' }
            ],
            result: {
                count: 1,
                id: goldenItem
            }
        });
    });

    // 34. Remove recipes that output any of the removed items
    // Explicit removal of tin_plate, heated_silver_ingot, and packing_container recipes
    event.remove({ output: 'overgeared_epic_knights:tin_plate' });
    event.remove({ input: 'overgeared_epic_knights:tin_plate' });
    event.remove({ output: 'overgeared:heated_silver_ingot' });
    event.remove({ input: 'overgeared:heated_silver_ingot' });
    event.remove({ output: 'caverns_and_chasms:packing_container' });
    event.remove({ input: 'caverns_and_chasms:packing_container' });
    REMOVED_ITEMS.forEach(itemId => {
        try {
            event.remove({ output: itemId });
            event.remove({ id: itemId });
        } catch (e) {
            // gracefully ignore if item does not exist
        }
    });

    // Remove all recipes from compatdelight that do NOT belong to naturalist integration
    try {
        event.remove({ mod: 'compatdelight', not: { id: /naturalist/ } });
    } catch (eCD) {}

    // Explicit removal of copper tools & armor recipes and smelting/blasting
    const COPPER_EQUIPMENT_REMOVED = [
        'minecraft:copper_sword',
        'minecraft:copper_axe',
        'minecraft:copper_pickaxe',
        'minecraft:copper_shovel',
        'minecraft:copper_hoe',
        'minecraft:copper_helmet',
        'minecraft:copper_chestplate',
        'minecraft:copper_leggings',
        'minecraft:copper_boots'
    ];
    COPPER_EQUIPMENT_REMOVED.forEach(id => {
        try {
            event.remove({ output: id });
            event.remove({ id: id });
        } catch (e) {}
    });

    // 35. Remove all Craftsman's Anvil recipes
    event.remove({ type: 'stoneycore:craftman_anvil_crafting' });

    // 36. Remove regular crafting recipes for Iron's Artifice boss modifiers
    event.remove({ output: 'irons_artifice:frozen_jacket_modifier' });
    event.remove({ id: 'irons_artifice:frozen_jacket_modifier' });
    event.remove({ output: 'irons_artifice:singularity_charge_modifier' });
    event.remove({ id: 'irons_artifice:singularity_charge_modifier' });
    event.remove({ output: 'irons_artifice:soulfire_coin_modifier' });
    event.remove({ id: 'irons_artifice:soulfire_coin_modifier' });
    event.remove({ output: 'irons_artifice:incendiary_tip_modifier' });
    event.remove({ id: 'irons_artifice:incendiary_tip_modifier' });

    // 37. Replace overgeared:empty_blueprint with mca:blueprint and remove overgeared:empty_blueprint
    event.replaceInput({}, 'overgeared:empty_blueprint', 'mca:blueprint');
    event.remove({ output: 'overgeared:empty_blueprint' });
    event.remove({ id: 'overgeared:empty_blueprint' });

    // 38. Iron's Artifice: steel_core_modifier crafted from Overgeared steel
    event.remove({ id: 'irons_artifice:steel_core_modifier' });
    event.remove({ output: 'irons_artifice:steel_core_modifier' });
    event.shaped('irons_artifice:steel_core_modifier', [
        ' I ',
        ' S ',
        'IBI'
    ], {
        I: 'overgeared:steel_ingot',
        S: 'overgeared:steel_block',
        B: 'irons_artifice:blackpowder'
    });

    // 39. Farmer's Delight cutting board recipe for leather strip with shears (3 guaranteed + 50% chance for +1)
    event.remove({ id: 'magistuarmory:leather_strip' });
    event.custom({
        type: 'farmersdelight:cutting',
        ingredients: [
            { item: 'minecraft:leather' }
        ],
        tool: [
            { item: 'minecraft:shears' },
            { tag: 'c:tools/shears' }
        ],
        result: [
            {
                item: {
                    count: 3,
                    id: 'magistuarmory:leather_strip'
                }
            },
            {
                chance: 0.5,
                item: {
                    count: 1,
                    id: 'magistuarmory:leather_strip'
                }
            }
        ],
        sound: {
            sound_id: 'minecraft:entity.sheep.shear'
        }
    });

    // 40. Brown wool from 3 pieces of Naturalist fur
    event.shapeless('minecraft:brown_wool', [
        'naturalist:fur',
        'naturalist:fur',
        'naturalist:fur'
    ]);

    // 41. Knights & Heraldry surcoats crafted with magistuarmory:woolen_fabric instead of vanilla wool
    event.remove({ id: 'knightsheraldry:surcoat' });
    event.shaped('knightsheraldry:surcoat', [
        'WWW',
        'WLW',
        'W W'
    ], {
        W: 'magistuarmory:woolen_fabric',
        L: 'minecraft:leather'
    });

    event.remove({ id: 'knightsheraldry:surcoat_sleeveless' });
    event.shaped('knightsheraldry:surcoat_sleeveless', [
        'W W',
        'WLW',
        'WWW'
    ], {
        W: 'magistuarmory:woolen_fabric',
        L: 'minecraft:leather'
    });

    event.remove({ id: 'knightsheraldry:civilian_surcoat' });
    event.shaped('knightsheraldry:civilian_surcoat', [
        'WWW',
        'WSW',
        'W W'
    ], {
        W: 'magistuarmory:woolen_fabric',
        S: 'minecraft:string'
    });

    event.remove({ id: 'knightsheraldry:giornea' });
    event.shaped('knightsheraldry:giornea', [
        'WDW',
        'WLW',
        'WGW'
    ], {
        W: 'magistuarmory:woolen_fabric',
        D: 'minecraft:brown_dye',
        L: 'minecraft:leather',
        G: 'minecraft:gold_ingot'
    });

    // 42. Explicit removal of all diamond weapon recipes (smithing, crafting, and inputs)
    const DIAMOND_WEAPON_RECIPES = [
        'overgeared:steel_sword_to_diamond_sword',
        'minecraft:diamond_spear_smithing',
        'overgeared_epic_knights:smithing/steel_ahlspiess_to_diamond_ahlspiess',
        'overgeared_epic_knights:smithing/steel_bastardsword_to_diamond_bastardsword',
        'overgeared_epic_knights:smithing/steel_chainmorgenstern_to_diamond_chainmorgenstern',
        'overgeared_epic_knights:smithing/steel_claymore_to_diamond_claymore',
        'overgeared_epic_knights:smithing/steel_concavehalberd_to_diamond_concavehalberd',
        'overgeared_epic_knights:smithing/steel_estoc_to_diamond_estoc',
        'overgeared_epic_knights:smithing/steel_guisarme_to_diamond_guisarme',
        'overgeared_epic_knights:smithing/steel_heavymace_to_diamond_heavymace',
        'overgeared_epic_knights:smithing/steel_heavywarhammer_to_diamond_heavywarhammer',
        'overgeared_epic_knights:smithing/steel_katzbalger_to_diamond_katzbalger',
        'overgeared_epic_knights:smithing/steel_lochaberaxe_to_diamond_lochaberaxe',
        'overgeared_epic_knights:smithing/steel_lucernhammer_to_diamond_lucernhammer',
        'overgeared_epic_knights:smithing/steel_morgenstern_to_diamond_morgenstern',
        'overgeared_epic_knights:smithing/steel_pike_to_diamond_pike',
        'overgeared_epic_knights:smithing/steel_ranseur_to_diamond_ranseur',
        'overgeared_epic_knights:smithing/steel_shortsword_to_diamond_shortsword',
        'overgeared_epic_knights:smithing/steel_stylet_to_diamond_stylet',
        'overgeared_epic_knights:smithing/steel_zweihander_to_diamond_zweihander'
    ];
    DIAMOND_WEAPON_RECIPES.forEach(recId => {
        event.remove({ id: recId });
    });
    event.remove({ id: /.*_to_diamond_sword/ });
    event.remove({ id: /^overgeared_epic_knights:smithing\/.*_to_diamond_.*/ });
    event.remove({ id: /^magistuarmory:diamond_.*/ });
    event.remove({ output: /^magistuarmory:diamond_.*/ });
    event.remove({ input: 'minecraft:diamond_sword' });
    event.remove({ input: 'minecraft:diamond_spear' });
    event.remove({ input: /^magistuarmory:diamond_.*/ });

    // 43. Remove smithing recipes that upgrade diamond weapons to netherite (since diamond weapons are unobtainable)
    event.remove({ id: 'minecraft:netherite_sword_smithing' });
    event.remove({ id: 'minecraft:netherite_spear_smithing' });
    event.remove({ id: /^magistuarmory:netherite_.*_smithing$/ });

    // 44. Remove diamond nautilus armor
    event.remove({ id: 'minecraft:diamond_nautilus_armor' });
    event.remove({ output: 'minecraft:diamond_nautilus_armor' });

    
    // 45. Caverns & Chasms & Overgeared: Replace copper nuggets with minecraft:copper_nugget
    event.replaceInput({}, 'caverns_and_chasms:copper_nugget', 'minecraft:copper_nugget');
    event.replaceInput({}, 'overgeared:copper_nugget', 'minecraft:copper_nugget');
    event.replaceOutput({}, 'caverns_and_chasms:copper_nugget', 'minecraft:copper_nugget');
    event.replaceOutput({}, 'overgeared:copper_nugget', 'minecraft:copper_nugget');
    event.remove({ output: 'caverns_and_chasms:copper_nugget' });
    event.remove({ output: 'overgeared:copper_nugget' });
    event.remove({ id: 'caverns_and_chasms:copper_nugget' });
    event.remove({ id: 'overgeared:copper_nugget' });

    // Crafting: 1 copper ingot <-> 9 copper nuggets
    event.remove({ id: 'minecraft:copper_ingot_from_nuggets' });
    event.remove({ id: 'minecraft:copper_nugget_from_copper_ingot' });
    event.shapeless('9x minecraft:copper_nugget', ['minecraft:copper_ingot']).id('midlee:copper_nuggets_from_ingot');
    event.shaped('minecraft:copper_ingot', ['NNN', 'NNN', 'NNN'], { N: 'minecraft:copper_nugget' }).id('midlee:copper_ingot_from_nuggets');

    // 46. Remove Caverns & Chasms bundle recipe (favor VanillaBackport)
    event.remove({ id: 'caverns_and_chasms:bundle' });

    // 47. Remove necromium block decrafting back into ingots
    event.remove({ id: 'caverns_and_chasms:necromium_ingot_from_necromium_block' });
    event.remove({ input: 'caverns_and_chasms:necromium_block', output: 'caverns_and_chasms:necromium_ingot' });

    console.info(`[KubeJS] Successfully removed recipes for ${REMOVED_ITEMS.length} items and registered custom forging/pressing recipes.`);
});

// LootJS: Custom loot modifiers for ores, chests, and mobs
LootJS.modifiers(event => {
    // 1. Diamond Ore & Deepslate Diamond Ore: Diamond -> Diamond Shard (preserving count for Fortune scaling)
    event.addBlockModifier(['minecraft:diamond_ore', 'minecraft:deepslate_diamond_ore'])
        .replaceLoot('minecraft:diamond', 'overgeared:diamond_shard', true);

    // 2. Chest loot tables: Diamond -> Diamond Shard, Iron Ingot -> Iron Nugget, remove Steel Ingots
    event.addTableModifier(LootType.CHEST)
        .replaceLoot('minecraft:diamond', 'overgeared:diamond_shard', true)
        .replaceLoot('minecraft:iron_ingot', 'minecraft:iron_nugget', true)
        .removeLoot('overgeared:steel_ingot')
        .removeLoot('magistuarmory:steel_ingot')
        .removeLoot('#c:ingots/steel');

    // 3. Entity (Mob) drops: Diamond -> Diamond Shard, Iron Ingot -> Iron Nugget (preserving count)
    event.addTableModifier(LootType.ENTITY)
        .replaceLoot('minecraft:diamond', 'overgeared:diamond_shard', true)
        .replaceLoot('minecraft:iron_ingot', 'minecraft:iron_nugget', true);

    // 4. Any other chest/dungeon/structure loot tables across all mods
    event.addTableModifier(/.*(chest|vault|spawner|ruin|temple|pyramid|shipwreck|village|dungeon|mansion|stronghold|fortress|bastion|end_city|mineshaft|ancient_city|trial_chambers?).*/)
        .replaceLoot('minecraft:diamond', 'overgeared:diamond_shard', true)
        .replaceLoot('minecraft:iron_ingot', 'minecraft:iron_nugget', true)
        .removeLoot('overgeared:steel_ingot')
        .removeLoot('magistuarmory:steel_ingot')
        .removeLoot('#c:ingots/steel');

    // 5. Remove hidden weapons/items and replace old armor with Knights & Heraldry counterparts in loot tables
    event.addTableModifier(/.*/)
        .removeLoot(REMOVED_ITEMS)
        .replaceLoot('caverns_and_chasms:copper_nugget', 'minecraft:copper_nugget', true)
        .replaceLoot('overgeared:copper_nugget', 'minecraft:copper_nugget', true)
        .replaceLoot('magistuarmory:steel_plate', 'overgeared:steel_plate', true)
        .replaceLoot('magistuarmory:steel_ingot', 'overgeared:steel_ingot', true)
        .replaceLoot('magistuarmory:barbute', 'knightsheraldry:barbute', true)
        .replaceLoot('magistuarmory:cuirassier_helmet', 'knightsheraldry:burgonet', true)
        .replaceLoot('magistuarmory:kettlehat', 'knightsheraldry:kettle_helm', true)
        .replaceLoot('magistuarmory:norman_helmet', 'knightsheraldry:nasal_helm', true)
        .replaceLoot('magistuarmory:bascinet', 'knightsheraldry:bascinet', true)
        .replaceLoot('magistuarmory:armet', 'knightsheraldry:armet', true)
        .replaceLoot('magistuarmory:chainmail_helmet', Item.of(KH_MAIL_COIF), true)
        .replaceLoot('magistuarmory:chainmail_chestplate', Item.of(KH_HAUBERK), true)
        .replaceLoot('magistuarmory:chainmail_leggings', Item.of(KH_MAIL_BREECHES), true)
        .replaceLoot('magistuarmory:chainmail_boots', Item.of(KH_MAIL_BOOTS), true)
        .replaceLoot('minecraft:chainmail_helmet', Item.of(KH_MAIL_COIF), true)
        .replaceLoot('minecraft:chainmail_chestplate', Item.of(KH_HAUBERK), true)
        .replaceLoot('minecraft:chainmail_leggings', Item.of(KH_MAIL_BREECHES), true)
        .replaceLoot('minecraft:chainmail_boots', Item.of(KH_MAIL_BOOTS), true)
        .replaceLoot('minecraft:leather_helmet', Item.of(KH_QUILTED_COIF), true)
        .replaceLoot('minecraft:leather_chestplate', Item.of(KH_GAMBESON), true)
        .replaceLoot('minecraft:leather_leggings', Item.of(KH_GAMBESON_BREECHES), true)
        .replaceLoot('minecraft:leather_boots', Item.of(KH_GAMBESON_BOOTS), true)
        .replaceLoot('magistuarmory:brigandine_chestplate', 'knightsheraldry:brigandine', true);

    // 6. Frostmaw drop: Frozen Jacket Modifier
    event.addEntityModifier('mowziesmobs:frostmaw')
        .replaceLoot('mowziesmobs:ice_crystal', 'irons_artifice:frozen_jacket_modifier')
        .addLoot('irons_artifice:frozen_jacket_modifier');

    // 7. Sculptor test trial reward: Singularity Charge Modifier
    event.addTableModifier('mowziesmobs:entities/sculptor_test')
        .replaceLoot('mowziesmobs:earthrend_gauntlet', 'irons_artifice:singularity_charge_modifier')
        .addLoot('irons_artifice:singularity_charge_modifier');

    // 8. Underworld Knight: drops Knight Sword + Soulfire Coin Modifier
    event.addEntityModifier('block_factorys_bosses:underworld_knight')
        .addLoot('irons_artifice:soulfire_coin_modifier');

    // 9. Infernal Dragon: drops Incendiary Tip Modifier
    event.addEntityModifier('block_factorys_bosses:infernal_dragon')
        .addLoot('irons_artifice:incendiary_tip_modifier');

    console.info('[LootJS] Registered loot modifiers: Diamond ores -> Diamond Shards, Chests/Mobs Diamond -> Shard, Iron Ingot -> Nugget, Boss Drops, Chests Steel Ingot removed.');
});

// =========================================================================================
// Dynamic Mob Equipment: Epic Knights weapons based on world survival days
// Capped at Day 200: equipment probability does not increase further after 200 days.
// Equipped weapons have 0% drop chance and are completely prevented from dropping upon death.
// (Knights & Heraldry modular armor for mobs and NPCs is handled by heraldry_mca_compat mod)
// =========================================================================================

const HOSTILE_EQUIP_MOBS = new Set([
    'minecraft:zombie',
    'minecraft:zombie_villager',
    'minecraft:husk',
    'minecraft:drowned',
    'minecraft:skeleton',
    'minecraft:stray',
    'minecraft:wither_skeleton',
    'minecraft:piglin',
    'minecraft:zombified_piglin'
]);

const MOB_WEAPONS = {
    tier1: [
        'magistuarmory:iron_shortsword',
        'magistuarmory:copper_shortsword',
        'magistuarmory:iron_bastardsword',
        'magistuarmory:iron_heavymace'
    ],
    tier2: [
        'magistuarmory:steel_shortsword',
        'magistuarmory:steel_bastardsword',
        'magistuarmory:steel_pike',
        'magistuarmory:steel_heavymace',
        'magistuarmory:iron_lochaberaxe',
        'magistuarmory:steel_heavywarhammer'
    ],
    tier3: [
        'magistuarmory:steel_flamebladedsword',
        'magistuarmory:steel_concavehalberd',
        'magistuarmory:steel_lucernhammer',
        'magistuarmory:steel_lochaberaxe'
    ]
};

function getRandomElement(arr) {
    return arr[Math.floor(Math.random() * arr.length)];
}

EntityEvents.spawned(function(event) {
    try {
        var mob = event.entity;
        if (!mob || !mob.isLiving()) return;

        var typeStr = String(mob.type);
        if (!HOSTILE_EQUIP_MOBS.has(typeStr)) return;

        // Ensure newly spawned mobs are only processed once
        if (mob.persistentData.getBoolean('midlee_equipped')) return;
        mob.persistentData.putBoolean('midlee_equipped', true);

        var level = event.level;
        if (!level) return;

        // Calculate days survived in the world safely (avoid NaN from missing bean property)
        var day = 0;
        try {
            var rawTime = 0;
            if (typeof level.getDayTime === 'function') {
                rawTime = level.getDayTime();
            } else if (typeof level.dayTime === 'number') {
                rawTime = level.dayTime;
            } else if (level.minecraftLevel && typeof level.minecraftLevel.getDayTime === 'function') {
                rawTime = level.minecraftLevel.getDayTime();
            }
            var num = Number(rawTime);
            if (!isNaN(num) && num > 0) {
                day = Math.floor(num / 24000);
            }
        } catch (eTime) {
            day = 0;
        }
        if (typeof day !== 'number' || isNaN(day) || day < 0) {
            day = 0;
        }

        var progress = Math.min(day / 200.0, 1.0);
        if (isNaN(progress)) progress = 0.0;

        // Weapon equipping chance:
        // Day 0: only 5% of zombies/mobs get weapons, 1% of skeletons
        // Day 200+: 35% of zombies/mobs, 10% of skeletons
        var isSkeleton = typeStr.includes('skeleton') || typeStr.includes('stray');
        var equipChance = isSkeleton ? (0.01 + 0.09 * progress) : (0.05 + 0.30 * progress);
        if (Math.random() >= equipChance) return;

        // Mark mob so that custom weapon NEVER drops upon death
        mob.persistentData.putBoolean('midlee_no_drop', true);

        // Select equipment tier based on day progress
        // At day 0 (progress = 0): 100% Tier 1 (copper/iron shortsword, bastardsword, heavymace)
        // At day 100 (progress = 0.5): 50% Tier 1, 39% Tier 2, 11% Tier 3
        // At day 200+ (progress = 1.0): 30% Tier 1, 48% Tier 2, 22% Tier 3
        var rollTier = Math.random();
        var pHeavy = 0.22 * progress;
        var pMed = 0.48 * progress;

        var tierWeapons;
        if (rollTier < pHeavy) {
            tierWeapons = MOB_WEAPONS.tier3;
        } else if (rollTier < pHeavy + pMed) {
            tierWeapons = MOB_WEAPONS.tier2;
        } else {
            tierWeapons = MOB_WEAPONS.tier1;
        }

        var weapon = getRandomElement(tierWeapons);
        mob.setMainHandItem(weapon);

        // Set drop chance on main hand to 0.0 (armor drop chance is managed by heraldry_mca_compat)
        try {
            var EquipmentSlot = Java.loadClass('net.minecraft.world.entity.EquipmentSlot');
            if (EquipmentSlot && EquipmentSlot.MAINHAND) {
                mob.setDropChance(EquipmentSlot.MAINHAND, 0.0);
            }
        } catch (e) {
            // Ignore if Class not loaded, EntityEvents.drops guarantees no drop
        }
    } catch (err) {
        console.error('[KubeJS Mob Gear] Error equipping entity: ' + err);
    }
});

// Villager trade sanitizer helper functions:
const BuiltInRegistries = Java.loadClass('net.minecraft.core.registries.BuiltInRegistries');

function getTradeItemId(stack) {
    if (!stack) return '';
    try {
        if (typeof stack.isEmpty === 'function' && stack.isEmpty()) return '';
        if (typeof stack.getItem === 'function') {
            const item = stack.getItem();
            if (item) {
                const rl = BuiltInRegistries.ITEM.getKey(item);
                if (rl) return String(rl.toString());
            }
        }
        if (stack.id) return String(stack.id);
        if (typeof stack.getId === 'function') return String(stack.getId());
    } catch (e) {}
    return '';
}

function shouldRemoveTradeOffer(offer) {
    if (!offer) return false;
    try {
        const resStack = typeof offer.getResult === 'function' ? offer.getResult() : offer.result;
        const resId = getTradeItemId(resStack);
        if (resId && REMOVED_SET.has(resId)) return true;

        const costAStack = typeof offer.getCostA === 'function' ? offer.getCostA() : (typeof offer.getBaseCostA === 'function' ? offer.getBaseCostA() : offer.costA);
        const costAId = getTradeItemId(costAStack);
        if (costAId && REMOVED_SET.has(costAId)) return true;

        const costBStack = typeof offer.getCostB === 'function' ? offer.getCostB() : offer.costB;
        const costBId = getTradeItemId(costBStack);
        if (costBId && REMOVED_SET.has(costBId)) return true;
    } catch (e) {}
    return false;
}

function sanitizeOffers(offers) {
    if (!offers) return;
    try {
        const size = offers.size();
        for (let i = size - 1; i >= 0; i--) {
            const offer = offers.get(i);
            if (shouldRemoveTradeOffer(offer)) {
                offers.remove(i);
            }
        }
    } catch (e) {}
}

let villagerTradesSanitizeCounter = 0;
LevelEvents.tick(event => {
    try {
        if (event.level.isClientSide()) return;
        villagerTradesSanitizeCounter++;
        if (villagerTradesSanitizeCounter % 20 !== 0) return; // run once every 20 ticks (1 second)

        const entities = event.level.entities;
        if (!entities) return;

        entities.forEach(mob => {
            if (!mob || !mob.isLiving()) return;
            const typeStr = String(mob.type);

            // Sanitize villager trades for MCA, vanilla villagers, wandering traders
            if (typeStr.startsWith('mca:') || typeStr === 'minecraft:villager' || typeStr === 'minecraft:wandering_trader') {
                if (typeof mob.getOffers === 'function') {
                    const offers = mob.getOffers();
                    if (offers && !offers.isEmpty()) {
                        sanitizeOffers(offers);
                    }
                }
            }
        });
    } catch (errTick) {
        // Ignore tick errors
    }
});

// Extra drop prevention guarantee: Purge any Epic Knights weapons dropped by custom equipped mobs and diamond spears
EntityEvents.drops(event => {
    try {
        const deadMob = event.entity;
        const drops = event.drops;
        if (drops) {
            for (let i = drops.size() - 1; i >= 0; i--) {
                const drop = drops.get(i);
                if (drop && drop.item) {
                    const id = String(drop.item.id);
                    if (id === 'minecraft:diamond_spear') {
                        drops.remove(i);
                        continue;
                    }
                    if (deadMob && deadMob.persistentData.getBoolean('midlee_no_drop') && id.startsWith('magistuarmory:')) {
                        drops.remove(i);
                    }
                }
            }
        }
    } catch (e) {
        // gracefully ignore
    }
});

// Purge diamond spear from player inventory immediately
PlayerEvents.inventoryChanged(event => {
    try {
        const item = event.item;
        if (item && String(item.id) === 'minecraft:diamond_spear') {
            item.count = 0;
        }
    } catch (e) {
        // gracefully ignore
    }
});

// Interactive villager trade sanitizer: Remove any offers for removed items (armor, tools, etc.)
ItemEvents.entityInteracted(event => {
    try {
        const target = event.target;
        if (!target) return;
        const targetType = String(target.type);
        if (!targetType.startsWith('mca:') && targetType !== 'minecraft:villager' && targetType !== 'minecraft:wandering_trader') return;

        if (typeof target.getOffers === 'function') {
            const offers = target.getOffers();
            if (offers && !offers.isEmpty()) {
                sanitizeOffers(offers);
            }
        }
    } catch (errTrade) {
        // gracefully ignore
    }
});

// Server loaded: Override villager trades for Armorer, Weaponsmith, and Toolsmith with modded items & Knights & Heraldry armor
ServerEvents.loaded(function(event) {
    try {
        var VillagerTrades = Java.loadClass('net.minecraft.world.entity.npc.VillagerTrades');
        var ResourceLocation = Java.loadClass('net.minecraft.resources.ResourceLocation');
        var ItemsForEmeralds = Java.loadClass('net.minecraft.world.entity.npc.VillagerTrades$ItemsForEmeralds');
        var EmeraldForItems = Java.loadClass('net.minecraft.world.entity.npc.VillagerTrades$EmeraldForItems');
        var ItemsAndEmeraldsToItems = Java.loadClass('net.minecraft.world.entity.npc.VillagerTrades$ItemsAndEmeraldsToItems');
        var VillagerProfession = Java.loadClass('net.minecraft.world.entity.npc.VillagerProfession');
        var Arrays = Java.loadClass('java.util.Arrays');
        var sampleListingArray = null;

        var mapClass = Java.loadClass('java.util.Map');
        var objectClass = Java.loadClass('java.lang.Object');
        var mapGet = function(m, k) {
            if (!m) return null;
            try {
                return mapClass.getMethod('get', objectClass).invoke(m, k);
            } catch (e) {
                return m[String(k)] || null;
            }
        };

        var getItem = function(id) { return BuiltInRegistries.ITEM.get(ResourceLocation.parse(id)); };
        var createListingArray = function(list) {
            if (!sampleListingArray) {
                var m = mapGet(VillagerTrades.TRADES, VillagerProfession.ARMORER);
                if (m) {
                    sampleListingArray = mapGet(m, 1) || m[1];
                }
            }
            var arr = Arrays.copyOf(sampleListingArray, list.length);
            for (var i = 0; i < list.length; i++) {
                arr[i] = list[i];
            }
            return arr;
        };

        var NETHERITE_SHIELDS = [
            'magistuarmory:netherite_heatershield',
            'magistuarmory:netherite_target',
            'magistuarmory:netherite_rondache',
            'magistuarmory:netherite_buckler',
            'magistuarmory:netherite_tartsche',
            'magistuarmory:netherite_ellipticalshield',
            'magistuarmory:netherite_roundshield',
            'magistuarmory:netherite_pavese',
            'magistuarmory:netherite_kiteshield'
        ];

        var NETHERITE_WEAPONS = [
            'minecraft:netherite_sword',
            'minecraft:netherite_spear',
            'magistuarmory:netherite_bastardsword',
            'magistuarmory:netherite_claymore',
            'magistuarmory:netherite_heavymace',
            'magistuarmory:netherite_heavywarhammer',
            'magistuarmory:netherite_lucernhammer',
            'magistuarmory:netherite_morgenstern',
            'magistuarmory:netherite_pike',
            'magistuarmory:netherite_shortsword',
            'magistuarmory:netherite_zweihander',
            'magistuarmory:netherite_estoc',
            'magistuarmory:netherite_concavehalberd',
            'magistuarmory:netherite_flamebladedsword',
            'magistuarmory:netherite_chivalrylance',
            'magistuarmory:netherite_chainmorgenstern',
            'magistuarmory:netherite_katzbalger',
            'magistuarmory:netherite_ranseur',
            'magistuarmory:netherite_guisarme',
            'magistuarmory:netherite_lochaberaxe',
            'magistuarmory:netherite_stylet',
            'magistuarmory:netherite_ahlspiess'
        ];

        // Armorer trades: Replace vanilla armor trades with Knights & Heraldry armor and Master unchanted netherite shields (1 netherite ingot + emeralds)
        var armorerMap = mapGet(VillagerTrades.TRADES, VillagerProfession.ARMORER);
        if (armorerMap) {
            armorerMap.put(1, createListingArray([
                new EmeraldForItems(getItem('minecraft:coal'), 15, 16, 2),
                new ItemsForEmeralds(getItem('knightsheraldry:quilted_coif'), 3, 1, 12, 1),
                new ItemsForEmeralds(getItem('knightsheraldry:gambeson'), 7, 1, 12, 1),
                new ItemsForEmeralds(getItem('knightsheraldry:gambeson_breeches'), 5, 1, 12, 1),
                new ItemsForEmeralds(getItem('knightsheraldry:gambeson_boots'), 4, 1, 12, 1)
            ]));
            armorerMap.put(2, createListingArray([
                new EmeraldForItems(getItem('minecraft:iron_ingot'), 4, 12, 10),
                new ItemsForEmeralds(getItem('knightsheraldry:nasal_helm'), 7, 1, 12, 5),
                new ItemsForEmeralds(getItem('knightsheraldry:kettle_helm'), 8, 1, 12, 5),
                new ItemsForEmeralds(getItem('knightsheraldry:arming_hose'), 6, 1, 12, 5),
                new ItemsForEmeralds(getItem('minecraft:bell'), 36, 1, 12, 1)
            ]));
            armorerMap.put(3, createListingArray([
                new EmeraldForItems(getItem('minecraft:lava_bucket'), 1, 12, 20),
                new ItemsForEmeralds(getItem('knightsheraldry:brigandine'), 16, 1, 12, 10),
                new ItemsForEmeralds(getItem('knightsheraldry:brigandine_cuisses'), 12, 1, 12, 10),
                new ItemsForEmeralds(getItem('knightsheraldry:greaves'), 9, 1, 12, 10),
                new ItemsForEmeralds(getItem('magistuarmory:iron_heatershield'), 5, 1, 12, 10)
            ]));
            armorerMap.put(4, createListingArray([
                new EmeraldForItems(getItem('overgeared:steel_ingot'), 4, 12, 30),
                new ItemsForEmeralds(getItem('knightsheraldry:bascinet'), 15, 1, 12, 15),
                new ItemsForEmeralds(getItem('knightsheraldry:barbute'), 15, 1, 12, 15),
                new ItemsForEmeralds(getItem('knightsheraldry:plate_cuisses'), 18, 1, 12, 15)
            ]));
            var armorerLevel5List = [
                new EmeraldForItems(getItem('minecraft:diamond'), 1, 12, 30),
                new ItemsForEmeralds(getItem('knightsheraldry:plate_cuirass'), 25, 1, 12, 30),
                new ItemsForEmeralds(getItem('knightsheraldry:sabatons'), 12, 1, 12, 30),
                new ItemsForEmeralds(getItem('knightsheraldry:armet'), 20, 1, 12, 30)
            ];
            NETHERITE_SHIELDS.forEach(function(shieldId) {
                var it = getItem(shieldId);
                if (it) {
                    armorerLevel5List.push(new ItemsAndEmeraldsToItems(getItem('minecraft:netherite_ingot'), 1, 24, it, 1, 3, 30, 0.05));
                }
            });
            armorerMap.put(5, createListingArray(armorerLevel5List));
        }

        // Weaponsmith trades: Replace vanilla diamond weapons with Overgeared / Epic Knights steel weapons and Master unchanted netherite weapons (1 netherite ingot + emeralds)
        var weaponMap = mapGet(VillagerTrades.TRADES, VillagerProfession.WEAPONSMITH);
        if (weaponMap) {
            weaponMap.put(1, createListingArray([
                new EmeraldForItems(getItem('minecraft:coal'), 15, 16, 2),
                new ItemsForEmeralds(getItem('overgeared:steel_sword'), 6, 1, 12, 1),
                new ItemsForEmeralds(getItem('magistuarmory:iron_bastardsword'), 5, 1, 12, 1)
            ]));
            weaponMap.put(2, createListingArray([
                new EmeraldForItems(getItem('minecraft:iron_ingot'), 4, 12, 10),
                new ItemsForEmeralds(getItem('minecraft:bell'), 36, 1, 12, 5)
            ]));
            weaponMap.put(3, createListingArray([
                new EmeraldForItems(getItem('minecraft:flint'), 24, 12, 20),
                new ItemsForEmeralds(getItem('overgeared:steel_axe'), 8, 1, 12, 10)
            ]));
            weaponMap.put(4, createListingArray([
                new EmeraldForItems(getItem('overgeared:steel_ingot'), 4, 12, 30),
                new ItemsForEmeralds(getItem('magistuarmory:steel_bastardsword'), 14, 1, 12, 15)
            ]));
            var weaponLevel5List = [
                new EmeraldForItems(getItem('minecraft:diamond'), 1, 12, 30),
                new ItemsForEmeralds(getItem('knightsheraldry:longsword'), 20, 1, 12, 30)
            ];
            NETHERITE_WEAPONS.forEach(function(weaponId) {
                var it = getItem(weaponId);
                if (it) {
                    weaponLevel5List.push(new ItemsAndEmeraldsToItems(getItem('minecraft:netherite_ingot'), 1, 24, it, 1, 3, 30, 0.05));
                }
            });
            weaponMap.put(5, createListingArray(weaponLevel5List));
        }

        // Toolsmith trades: Replace vanilla diamond tools with Overgeared steel tools
        var toolMap = mapGet(VillagerTrades.TRADES, VillagerProfession.TOOLSMITH);
        if (toolMap) {
            toolMap.put(1, createListingArray([
                new EmeraldForItems(getItem('minecraft:coal'), 15, 16, 2),
                new ItemsForEmeralds(getItem('minecraft:stone_axe'), 1, 1, 12, 1),
                new ItemsForEmeralds(getItem('minecraft:stone_shovel'), 1, 1, 12, 1),
                new ItemsForEmeralds(getItem('minecraft:stone_pickaxe'), 1, 1, 12, 1),
                new ItemsForEmeralds(getItem('minecraft:stone_hoe'), 1, 1, 12, 1)
            ]));
            toolMap.put(2, createListingArray([
                new EmeraldForItems(getItem('minecraft:iron_ingot'), 4, 12, 10),
                new ItemsForEmeralds(getItem('minecraft:bell'), 36, 1, 12, 5)
            ]));
            toolMap.put(3, createListingArray([
                new EmeraldForItems(getItem('minecraft:flint'), 30, 12, 20),
                new ItemsForEmeralds(getItem('overgeared:steel_axe'), 6, 1, 12, 10),
                new ItemsForEmeralds(getItem('overgeared:steel_shovel'), 5, 1, 12, 10),
                new ItemsForEmeralds(getItem('overgeared:steel_pickaxe'), 7, 1, 12, 10),
                new ItemsForEmeralds(getItem('overgeared:steel_hoe'), 4, 1, 12, 10)
            ]));
            toolMap.put(4, createListingArray([
                new EmeraldForItems(getItem('overgeared:steel_ingot'), 4, 12, 30),
                new ItemsForEmeralds(getItem('overgeared:steel_axe'), 10, 1, 12, 15),
                new ItemsForEmeralds(getItem('overgeared:steel_pickaxe'), 12, 1, 12, 15)
            ]));
            toolMap.put(5, createListingArray([
                new EmeraldForItems(getItem('minecraft:diamond'), 1, 12, 30),
                new ItemsForEmeralds(getItem('overgeared:steel_pickaxe'), 16, 1, 12, 30)
            ]));
        }

        // Leatherworker trades: Replace vanilla leather armor with Knights & Heraldry gambeson pieces
        var leatherworkerMap = mapGet(VillagerTrades.TRADES, VillagerProfession.LEATHERWORKER);
        if (leatherworkerMap) {
            leatherworkerMap.put(1, createListingArray([
                new EmeraldForItems(getItem('minecraft:flint'), 26, 16, 2),
                new ItemsForEmeralds(getItem('knightsheraldry:quilted_coif'), 3, 1, 12, 1),
                new ItemsForEmeralds(getItem('knightsheraldry:gambeson_boots'), 4, 1, 12, 1)
            ]));
            leatherworkerMap.put(2, createListingArray([
                new EmeraldForItems(getItem('minecraft:leather'), 6, 12, 10),
                new ItemsForEmeralds(getItem('knightsheraldry:gambeson_breeches'), 5, 1, 12, 5)
            ]));
            leatherworkerMap.put(3, createListingArray([
                new EmeraldForItems(getItem('minecraft:rabbit_hide'), 9, 12, 20),
                new ItemsForEmeralds(getItem('knightsheraldry:gambeson'), 7, 1, 12, 10)
            ]));
            leatherworkerMap.put(4, createListingArray([
                new EmeraldForItems(getItem('minecraft:turtle_scute'), 4, 12, 30),
                new ItemsForEmeralds(getItem('minecraft:saddle'), 6, 1, 12, 15)
            ]));
            leatherworkerMap.put(5, createListingArray([
                new EmeraldForItems(getItem('overgeared:diamond_shard'), 2, 12, 30),
                new ItemsForEmeralds(getItem('minecraft:saddle'), 6, 1, 12, 30)
            ]));
        }

        // MCA Adventurer trades: Remove diamond horse armor
        try {
            var ProfessionsMCA = Java.loadClass('net.conczin.mca.registry.ProfessionsMCA');
            if (ProfessionsMCA && ProfessionsMCA.ADVENTURER) {
                var adventurerMap = mapGet(VillagerTrades.TRADES, ProfessionsMCA.ADVENTURER);
                if (adventurerMap) {
                    adventurerMap.put(1, createListingArray([
                        new ItemsForEmeralds(getItem('minecraft:slime_ball'), 1, 1, 12, 1),
                        new ItemsForEmeralds(getItem('minecraft:leather_horse_armor'), 3, 1, 12, 1),
                        new ItemsForEmeralds(getItem('minecraft:saddle'), 4, 1, 12, 1),
                        new ItemsForEmeralds(getItem('minecraft:iron_horse_armor'), 5, 1, 12, 1),
                        new ItemsForEmeralds(getItem('overgeared:diamond_shard'), 4, 1, 12, 1),
                        new ItemsForEmeralds(getItem('minecraft:golden_horse_armor'), 10, 1, 12, 1),
                        new ItemsForEmeralds(getItem('minecraft:golden_apple'), 5, 1, 12, 1),
                        new ItemsForEmeralds(getItem('minecraft:enchanted_golden_apple'), 32, 1, 12, 1),
                        new ItemsForEmeralds(getItem('minecraft:bread'), 1, 10, 12, 1)
                    ]));
                }
            }
        } catch (eMCAAdv) {
            // ignore if MCA class not found
        }

        console.info('[KubeJS] Successfully updated VillagerTrades for Armorer, Weaponsmith, Toolsmith, Leatherworker, and MCA Adventurer.');
    } catch (errTrades) {
        console.error('[KubeJS] Error updating VillagerTrades: ' + errTrades);
    }
});

// Allow Overgeared copper pickaxe to mine Create zinc ore and blocks
ServerEvents.tags('block', event => {
    const ZINC_BLOCKS = [
        'create:zinc_ore',
        'create:deepslate_zinc_ore',
        'create:raw_zinc_block',
        'create:zinc_block'
    ];

    event.remove('minecraft:needs_iron_tool', ZINC_BLOCKS);
    event.add('overgeared:needs_copper_tool', ZINC_BLOCKS);
    event.remove('overgeared:incorrect_for_copper_tool', ZINC_BLOCKS);
    event.remove('minecraft:incorrect_for_copper_tool', ZINC_BLOCKS);

    event.add('minecraft:planks', [
        'ghosts:haunted_planks',
        'infernalexp:luminous_planks',
        'minecraft:pale_oak_planks',
        'minecraft:poplar_planks',
        'mowziesmobs:painted_acacia'
    ]);
    event.remove('minecraft:planks', [
        '#block_factorys_bosses:ship_planks',
        'block_factorys_bosses:plank',
        'block_factorys_bosses:big_oak_planks',
        'block_factorys_bosses:big_oak_planks_broken',
        'block_factorys_bosses:big_oak_planks_cracked',
        'block_factorys_bosses:big_oak_planks_straight',
        'block_factorys_bosses:big_oak_planks_variation',
        'block_factorys_bosses:big_oak_planks_wet',
        'block_factorys_bosses:big_oak_planks_wet_broken',
        'block_factorys_bosses:big_oak_planks_wet_cracked',
        'block_factorys_bosses:big_oak_planks_wet_straight',
        'block_factorys_bosses:big_oak_planks_wet_variation'
    ]);
});

// Disable weapon shield blocking from Knights & Heraldry (StoneyCore) and spears
const SPEARS_NO_BLOCK = [
    'minecraft:wooden_spear',
    'minecraft:stone_spear',
    'minecraft:copper_spear',
    'minecraft:iron_spear',
    'minecraft:golden_spear',
    'minecraft:netherite_spear'
];

ServerEvents.tags('item', event => {
    event.remove('c:armors/nautilus', 'minecraft:diamond_nautilus_armor');
    event.remove('c:tags/item/armors/nautilus', 'minecraft:diamond_nautilus_armor');
    event.add('c:tools/shears', 'minecraft:shears');
    event.add('c:shears', 'minecraft:shears');
    event.removeAll('stoneycore:weapons_shield');
    event.remove('stoneycore:weapons_shield', SPEARS_NO_BLOCK);
    event.remove('minecraft:spears', 'minecraft:diamond_spear');
    event.remove('c:spears', 'minecraft:diamond_spear');

    // Ensure all modded planks are tagged in minecraft:planks and c:planks
    const ALL_MODDED_PLANKS = [
        'ghosts:haunted_planks',
        'infernalexp:luminous_planks',
        'minecraft:pale_oak_planks',
        'minecraft:poplar_planks',
        'mowziesmobs:painted_acacia'
    ];
    event.add('minecraft:planks', ALL_MODDED_PLANKS);
    event.add('c:planks', ALL_MODDED_PLANKS);

    // Remove obsolete/deleted Bosses' Rise planks from minecraft:planks
    const REMOVED_BFB_PLANKS = [
        '#block_factorys_bosses:ship_planks',
        'block_factorys_bosses:plank',
        'block_factorys_bosses:big_oak_planks',
        'block_factorys_bosses:big_oak_planks_broken',
        'block_factorys_bosses:big_oak_planks_cracked',
        'block_factorys_bosses:big_oak_planks_straight',
        'block_factorys_bosses:big_oak_planks_variation',
        'block_factorys_bosses:big_oak_planks_wet',
        'block_factorys_bosses:big_oak_planks_wet_broken',
        'block_factorys_bosses:big_oak_planks_wet_cracked',
        'block_factorys_bosses:big_oak_planks_wet_straight',
        'block_factorys_bosses:big_oak_planks_wet_variation'
    ];
    event.remove('minecraft:planks', REMOVED_BFB_PLANKS);
    event.remove('c:planks', REMOVED_BFB_PLANKS);
});

// Prevent removed Bosses'Rise mobs from spawning
const REMOVED_BOSSES_ENTITIES = new Set([
    'block_factorys_bosses:yeti',
    'block_factorys_bosses:frozen_skeleton',
    'block_factorys_bosses:sandworm',
    'block_factorys_bosses:kraken',
    'block_factorys_bosses:kraken_cinematic',
    'block_factorys_bosses:kraken_tentacle',
    'block_factorys_bosses:ghost_tentacle',
    'block_factorys_bosses:pirate_captain',
    'block_factorys_bosses:pirate_rook',
    'block_factorys_bosses:crossbow_pirate',
    'caverns_and_chasms:copper_golem',
    'caverns_and_chasms:oxidized_copper_golem',
    'naturalist:rat'
]);

EntityEvents.spawned(function(event) {
    try {
        var entity = event.entity;
        if (!entity) return;
        var typeStr = String(entity.type);
        if (REMOVED_BOSSES_ENTITIES.has(typeStr)) {
            event.cancel();
            if (typeof entity.discard === 'function') {
                entity.discard();
            }
        }
    } catch (e) {}
});


// Fix: Remove 'overgeared:heated' component from Knights & Heraldry armor
ItemEvents.crafted(event => {
    let item = event.item;
    if (item && item.id && item.id.startsWith('knightsheraldry:')) {
        try {
            let ModComponents = Java.loadClass('net.stirdrem.overgeared.components.ModComponents');
            let heatedType = ModComponents.HEATED_COMPONENT.get();
            item.remove(heatedType);
        } catch (e) {}
    }
});

PlayerEvents.inventoryChanged(event => {
    let item = event.item;
    if (item && item.id && item.id.startsWith('knightsheraldry:')) {
        try {
            let ModComponents = Java.loadClass('net.stirdrem.overgeared.components.ModComponents');
            let heatedType = ModComponents.HEATED_COMPONENT.get();
            if (item.has(heatedType)) {
                item.remove(heatedType);
            }
        } catch (e) {}
    }
});


// Prevent placing ingots or other placed items on right-click
BlockEvents.placed(event => {
    let blockId = event.block.id;
    if (blockId && blockId.startsWith('caverns_and_chasms:') && blockId.endsWith('_placed')) {
        event.cancel();
    }
});
