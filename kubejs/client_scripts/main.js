// Client script for recipe viewers (EMI / JEI / REI)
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

RecipeViewerEvents.removeEntries('item', event => {
    REMOVED_ITEMS.forEach(itemId => {
        try {
            event.remove(itemId);
        } catch (e) {
            // gracefully ignore if item does not exist
        }
    });

    // Invalidate EMI recipes (Anvil repair, Grindstone, etc.) containing any removed item
    if (Platform.isModLoaded('emi')) {
        try {
            var EmiHidden = Java.loadClass('dev.emi.emi.runtime.EmiHidden');
            var EmiPort = Java.loadClass('dev.emi.emi.EmiPort');
            var Predicate = Java.loadClass('java.util.function.Predicate');
            var filter = new JavaAdapter(Predicate, {
                test: function(emiStack) {
                    if (!emiStack) return false;
                    try {
                        var item = emiStack.getItemStack ? emiStack.getItemStack().getItem() : null;
                        if (!item) return false;
                        var key = String(EmiPort.getItemRegistry().getKey(item));
                        return REMOVED_SET.has(key);
                    } catch (err) {
                        return false;
                    }
                }
            });
            EmiHidden.pluginDisabledFilters.add(filter);
            console.info('[KubeJS EMI] Registered disabled stack filter for removed items.');
        } catch (eEmi) {
            console.error('[KubeJS EMI] Error registering disabled filter in EMI: ' + eEmi);
        }

        try {
            var EmiRecipes = Java.loadClass('dev.emi.emi.registry.EmiRecipes');
            var EmiPort = Java.loadClass('dev.emi.emi.EmiPort');
            var Predicate = Java.loadClass('java.util.function.Predicate');
            var recipeFilter = new JavaAdapter(Predicate, {
                test: function(recipe) {
                    if (!recipe) return false;
                    try {
                        var outputs = recipe.getOutputs();
                        if (outputs) {
                            for (var i = 0; i < outputs.size(); i++) {
                                var s = outputs.get(i);
                                if (!s) continue;
                                var it = s.getItemStack ? s.getItemStack().getItem() : null;
                                if (it && REMOVED_SET.has(String(EmiPort.getItemRegistry().getKey(it)))) return true;
                            }
                        }
                        var inputs = recipe.getInputs();
                        if (inputs) {
                            for (var i = 0; i < inputs.size(); i++) {
                                var ing = inputs.get(i);
                                if (!ing) continue;
                                var stacks = ing.getEmiStacks();
                                if (stacks) {
                                    for (var j = 0; j < stacks.size(); j++) {
                                        var s = stacks.get(j);
                                        if (!s) continue;
                                        var it = s.getItemStack ? s.getItemStack().getItem() : null;
                                        if (it && REMOVED_SET.has(String(EmiPort.getItemRegistry().getKey(it)))) return true;
                                    }
                                }
                            }
                        }
                    } catch (err) {}
                    return false;
                }
            });
            EmiRecipes.invalidators.add(recipeFilter);
            console.info('[KubeJS EMI] Registered recipe invalidator for removed items.');
        } catch (eEmiRec) {
            console.error('[KubeJS EMI] Error registering recipe invalidator in EMI: ' + eEmiRec);
        }
    }

    console.info(`[KubeJS] Hidden ${REMOVED_ITEMS.length} items from recipe viewers.`);
});

RecipeViewerEvents.removeEntriesCompletely('item', event => {
    REMOVED_ITEMS.forEach(itemId => {
        try {
            event.remove(itemId);
        } catch (e) {
            // gracefully ignore if item does not exist
        }
    });
});

// Remove Create categories for removed machines, and Craftsman's Anvil category
RecipeViewerEvents.removeCategories(event => {
    const CATEGORIES_TO_REMOVE = [
        'create:packing',               // Compacting
        'create:pressing',              // Pressing
        'create:spout_filling',         // Filling by Spout
        'create:filling_by_spout',
        'create:mechanical_crafting',   // Mechanical Crafting
        'create:automatic_packing',     // Automated Packing
        'create:automatic_shaped',      // Automated Shaped Crafting
        'create:automatic_shapeless',   // Automated Shapeless Crafting
        'create:sawing',                // Sawing
        'create:draining',              // Item Draining
        'create:item_draining',
        'create:sequenced_assembly',    // Recipe Sequence (Sequenced Assembly)
        'stoneycore:craftman_anvil',    // Craftsman's Anvil
        'stoneycore:craftman_anvil_crafting',

        // Tag viewer categories in JEI/EMI (item, block, fluid, entity)
        'minecraft:tag_recipes/item',
        'minecraft:tag_recipes/block',
        'minecraft:tag_recipes/fluid',
        'minecraft:tag_recipes/entity_type',
        'jei:tag_recipes/item',
        'jei:tag_recipes/block',
        'jei:tag_recipes/fluid',
        'jei:tag_recipes/entity_type',
        'emi:item_tags',
        'emi:block_tags',
        'emi:fluid_tags',
        'emi:entity_type_tags'
    ];
    CATEGORIES_TO_REMOVE.forEach(catId => {
        event.remove(catId);
    });
    console.info(`[KubeJS] Removed ${CATEGORIES_TO_REMOVE.length} recipe viewer categories.`);
});

// Direct JEI Runtime cleanup:
// Note: When EMI is installed alongside JEI, KubeJS disables its built-in JEI integration.
// To ensure removed items are hidden from JEI as well as EMI, we purge them directly via JEI runtime API.
function purgeJeiRemovedItems() {
    try {
        if (!Platform.isModLoaded('jei')) return;
        var opt = Java.loadClass('mezz.jei.common.Internal').getOptionalJeiRuntime();
        if (!opt || !opt.isPresent()) return;
        var runtime = opt.get();
        var ingManager = runtime.getIngredientManager();
        var itemType = Java.loadClass('mezz.jei.api.constants.VanillaTypes').ITEM_STACK;
        var BuiltInRegistries = Java.loadClass('net.minecraft.core.registries.BuiltInRegistries');

        // 1. Purge removed items from ingredient sidebar
        var allStacks = ingManager.getAllIngredients(itemType);
        var toRemove = new java.util.ArrayList();
        for (var i = 0; i < allStacks.size(); i++) {
            var stack = allStacks.get(i);
            if (!stack) continue;
            var itemId = stack.id ? String(stack.id) : (stack.getItem() ? String(BuiltInRegistries.ITEM.getKey(stack.getItem())) : null);
            if (itemId && REMOVED_SET.has(itemId)) {
                toRemove.add(stack);
            }
        }
        if (!toRemove.isEmpty()) {
            ingManager.removeIngredientsAtRuntime(itemType, toRemove);
            console.info(`[KubeJS JEI] Purged ${toRemove.size()} removed item stacks from JEI ingredient list.`);
        }

        // 2. Hide synthetic Anvil and Grindstone repair recipes containing removed items
        var recipeManager = runtime.getRecipeManager();
        var RecipeTypes = Java.loadClass('mezz.jei.api.constants.RecipeTypes');

        // ANVIL recipes
        try {
            if (RecipeTypes.ANVIL) {
                var anvilLookup = recipeManager.createRecipeLookup(RecipeTypes.ANVIL);
                if (anvilLookup) {
                    var anvilRecipes = anvilLookup.get().toList();
                    var toHideAnvil = new java.util.ArrayList();
                    for (var j = 0; j < anvilRecipes.size(); j++) {
                        var r = anvilRecipes.get(j);
                        var match = false;
                        var outputs = r.getOutputs();
                        if (outputs) {
                            for (var k = 0; k < outputs.size(); k++) {
                                var s = outputs.get(k);
                                if (s && s.getItem() && REMOVED_SET.has(String(BuiltInRegistries.ITEM.getKey(s.getItem())))) {
                                    match = true;
                                    break;
                                }
                            }
                        }
                        if (!match) {
                            var left = r.getLeftInputs();
                            if (left) {
                                for (var k = 0; k < left.size(); k++) {
                                    var s = left.get(k);
                                    if (s && s.getItem() && REMOVED_SET.has(String(BuiltInRegistries.ITEM.getKey(s.getItem())))) {
                                        match = true;
                                        break;
                                    }
                                }
                            }
                        }
                        if (!match) {
                            var right = r.getRightInputs();
                            if (right) {
                                for (var k = 0; k < right.size(); k++) {
                                    var s = right.get(k);
                                    if (s && s.getItem() && REMOVED_SET.has(String(BuiltInRegistries.ITEM.getKey(s.getItem())))) {
                                        match = true;
                                        break;
                                    }
                                }
                            }
                        }
                        if (match) toHideAnvil.add(r);
                    }
                    if (!toHideAnvil.isEmpty()) {
                        recipeManager.hideRecipes(RecipeTypes.ANVIL, toHideAnvil);
                        console.info(`[KubeJS JEI] Hidden ${toHideAnvil.size()} anvil recipes for removed items.`);
                    }
                }
            }
        } catch (eAnvil) {
            console.error('[KubeJS JEI] Error hiding anvil recipes: ' + eAnvil);
        }

        // GRINDSTONE recipes
        try {
            if (RecipeTypes.GRINDSTONE) {
                var grindLookup = recipeManager.createRecipeLookup(RecipeTypes.GRINDSTONE);
                if (grindLookup) {
                    var grindRecipes = grindLookup.get().toList();
                    var toHideGrind = new java.util.ArrayList();
                    for (var j = 0; j < grindRecipes.size(); j++) {
                        var r = grindRecipes.get(j);
                        var match = false;
                        var outputs = r.getOutputs();
                        if (outputs) {
                            for (var k = 0; k < outputs.size(); k++) {
                                var s = outputs.get(k);
                                if (s && s.getItem() && REMOVED_SET.has(String(BuiltInRegistries.ITEM.getKey(s.getItem())))) {
                                    match = true;
                                    break;
                                }
                            }
                        }
                        if (!match) {
                            var top = r.getTopInputs();
                            if (top) {
                                for (var k = 0; k < top.size(); k++) {
                                    var s = top.get(k);
                                    if (s && s.getItem() && REMOVED_SET.has(String(BuiltInRegistries.ITEM.getKey(s.getItem())))) {
                                        match = true;
                                        break;
                                    }
                                }
                            }
                        }
                        if (!match) {
                            var bottom = r.getBottomInputs();
                            if (bottom) {
                                for (var k = 0; k < bottom.size(); k++) {
                                    var s = bottom.get(k);
                                    if (s && s.getItem() && REMOVED_SET.has(String(BuiltInRegistries.ITEM.getKey(s.getItem())))) {
                                        match = true;
                                        break;
                                    }
                                }
                            }
                        }
                        if (match) toHideGrind.add(r);
                    }
                    if (!toHideGrind.isEmpty()) {
                        recipeManager.hideRecipes(RecipeTypes.GRINDSTONE, toHideGrind);
                        console.info(`[KubeJS JEI] Hidden ${toHideGrind.size()} grindstone recipes for removed items.`);
                    }
                }
            }
        } catch (eGrind) {
            console.error('[KubeJS JEI] Error hiding grindstone recipes: ' + eGrind);
        }
    } catch (e) {
        console.error('[KubeJS JEI] Error purging items from JEI runtime: ' + e);
    }
}

var jeiPurged = false;
ClientEvents.loggedIn(event => {
    purgeJeiRemovedItems();
});

ClientEvents.tick(event => {
    if (!jeiPurged) {
        try {
            if (Platform.isModLoaded('jei')) {
                var opt = Java.loadClass('mezz.jei.common.Internal').getOptionalJeiRuntime();
                if (opt && opt.isPresent()) {
                    purgeJeiRemovedItems();
                    jeiPurged = true;
                }
            } else {
                jeiPurged = true;
            }
        } catch (e) {
            jeiPurged = true;
        }
    }
});



RecipeViewerEvents.removeRecipes(event => {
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
        'overgeared_epic_knights:smithing/steel_zweihander_to_diamond_zweihander',
        'minecraft:netherite_sword_smithing',
        'minecraft:netherite_spear_smithing'
    ];
    DIAMOND_WEAPON_RECIPES.forEach(r => {
        try {
            event.remove(r);
        } catch (e) {}
    });
});
