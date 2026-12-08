with open('scratch/apply_all_new_requests.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(18, 90):
    print(f"{i+1}: {lines[i].strip()}")

