import glob, zipfile

mods = glob.glob('mods/*.jar')
loaded_modids = set()
for m in mods:
    try:
        with zipfile.ZipFile(m, 'r') as z:
            for n in ['META-INF/neoforge.mods.toml', 'META-INF/mods.toml']:
                if n in z.namelist():
                    content = z.read(n).decode('utf-8', 'ignore')
                    for line in content.splitlines():
                        line = line.strip()
                        if line.startswith('modId='):
                            modid = line.split('=')[1].strip().strip('"').strip("'")
                            loaded_modids.add(modid)
    except Exception as e:
        pass

compat_modids = [
    'ad_astra', 'apotheosis', 'ae2', 'ars_nouveau', 'biomesoplenty', 'bloodmagic',
    'blue_skies', 'born_in_chaos_v1', 'bosses_of_mass_destruction', 'botania',
    'the_bumblezone', 'bygonenether', 'conjurer_illager', 'cyclic', 'deeperdarker',
    'draconicevolution', 'ecologics', 'enderio', 'enigmaticlegacy', 'enlightened_end',
    'evilcraft', 'bigreactors', 'forbidden_arcanus', 'friendsandfoes', 'graveyard',
    'hexerei', 'irons_spellbooks', 'legendarycreatures', 'malum', 'mekanism',
    'midnight', 'mowziesmobs', 'mutantmonsters', 'mysticalagriculture', 'naturalist',
    'naturesaura', 'nourished_nether', 'occultism', 'biomeswevegone', 'outer_end',
    'rats', 'refinedstorage', 'regions_unexplored', 'stalwart_dungeons', 'supplementaries',
    'toughasnails', 'tropicraft', 'yungscavebiomes', 'palegarden'
]

present = [m for m in compat_modids if m in loaded_modids]
print('Supported mods present in modpack:', present)
