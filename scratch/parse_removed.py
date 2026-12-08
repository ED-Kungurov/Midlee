with open("kubejs/server_scripts/main.js", "r", encoding="utf-8") as f:
    lines = f.readlines()

removed_items = []
for line in lines[3:875]:
    line = line.strip()
    if line.startswith("//"):
        continue
    # extract 'item:name'
    if "'" in line:
        parts = line.split("'")
        if len(parts) >= 2:
            removed_items.append(parts[1])

print("Total removed items:", len(removed_items))
create_items = [i for i in removed_items if i.startswith("create:")]
print("Create removed items:", len(create_items))
for item in create_items:
    print("  ", item)

