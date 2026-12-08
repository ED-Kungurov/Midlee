with open('scratch/analyze_collisions_deep.py', 'r', encoding='utf-8') as f:
    code = f.read()
exec(compile(code, 'analyze_collisions_deep.py', 'exec'))

print("=== ALL UNIQUE ITEMS IN COLLISIONS ===")
oek_colliding_items = set()
for k1, k2, _ in overlaps:
    if k1[0] == 'OEK':
        oek_colliding_items.add((k1[1], k1[2]))
    if k2[0] == 'OEK':
        oek_colliding_items.add((k2[1], k2[2]))

for rid, res_id in sorted(oek_colliding_items):
    rdata = all_recipes.get(('OEK', rid))
    print(f"Item: {res_id}")
    print(f"  Recipe file: {rid}")
    print(f"  Pattern: {rdata.get('pattern')}")
    print(f"  Key: {rdata.get('key')}")

