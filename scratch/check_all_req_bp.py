import os, json

kjs_dir = 'kubejs/data/overgeared_epic_knights/recipe'
req_true = []
req_false = []
no_req = []

for root, dirs, files in os.walk(kjs_dir):
    for f in files:
        if f.endswith('.json'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8') as fp:
                try:
                    data = json.load(fp)
                    if data.get('type') == 'overgeared:forging':
                        if data.get('requires_blueprint') is True:
                            req_true.append(p)
                        elif data.get('requires_blueprint') is False:
                            req_false.append(p)
                        else:
                            no_req.append(p)
                except:
                    pass

print(f"requires_blueprint == True: {len(req_true)}")
print(f"requires_blueprint == False: {len(req_false)}")
print(f"requires_blueprint not set: {len(no_req)}")

