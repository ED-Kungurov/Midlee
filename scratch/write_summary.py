import json

with open('scratch/analyze_collisions_deep.py', 'r', encoding='utf-8') as f:
    code = f.read()
exec(compile(code, 'analyze_collisions_deep.py', 'exec'))

og_collisions = [x for x in overlaps if x[0][0] == 'OG' or x[1][0] == 'OG']
oek_collisions = [x for x in overlaps if x[0][0] == 'OEK' and x[1][0] == 'OEK']

with open('scratch/collisions_summary.txt', 'w', encoding='utf-8') as f:
    f.write(f"=== COLLISIONS WITH BASE OVERGEARED RECIPES ({len(og_collisions)}) ===\n")
    for k1, k2, common in og_collisions:
        f.write(f"OG: {k1[2]} ({k1[1]})\n  vs OEK: {k2[2]} ({k2[1]})\n")
        f.write(f"  Slots count: {len(common)}\n\n")

    f.write(f"\n=== COLLISIONS BETWEEN OEK RECIPES ({len(oek_collisions)}) ===\n")
    for k1, k2, common in oek_collisions:
        f.write(f"OEK 1: {k1[2]} ({k1[1]})\n  vs OEK 2: {k2[2]} ({k2[1]})\n")
        f.write(f"  Slots count: {len(common)}\n\n")

print("Written to scratch/collisions_summary.txt")

