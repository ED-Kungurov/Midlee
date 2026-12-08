with open('scratch/inspect_all_oek_patterns.py', 'r', encoding='utf-8') as f:
    code = f.read()
exec(compile(code, 'inspect_all_oek_patterns.py', 'exec'))

by_shape = {}
for rid, rdata in active_oek.items():
    res = rdata.get('result', {})
    res_id = res.get('id') if isinstance(res, dict) else res
    pat = tuple(rdata.get('pattern', []))
    by_shape.setdefault(pat, []).append((res_id, rid))

print(f"Total distinct patterns used across all {len(active_oek)} active OEK recipes: {len(by_shape)}")
for pat, items in sorted(by_shape.items(), key=lambda x: len(x[1]), reverse=True):
    print(f"\nPattern: {pat} ({len(items)} items)")
    for res_id, rid in items[:5]:
        print(f"  {res_id} ({rid.split('/')[-1]})")
    if len(items) > 5:
        print(f"  ... and {len(items)-5} more")

