import json

with open('scratch/analyze_collisions_deep.py', 'r', encoding='utf-8') as f:
    code = f.read()
exec(compile(code, 'analyze_collisions_deep.py', 'exec'))

colliding_recipes = set()
for k1, k2, common in overlaps:
    colliding_recipes.add(k1)
    colliding_recipes.add(k2)

print(f"Total colliding recipe entities: {len(colliding_recipes)}")
for src, rid, res_id in sorted(colliding_recipes):
    rdata = all_recipes.get((src, rid))
    print(f"\n--- [{src}] {res_id} ({rid}) ---")
    pat = rdata.get('pattern', [])
    print(f"  Pattern: {pat}")
    key = rdata.get('key', {})
    print(f"  Key: {key}")

