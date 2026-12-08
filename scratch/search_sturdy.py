import os

target = "create:sturdy_sheet"
for root, dirs, files in os.walk("kubejs"):
    for file in files:
        path = os.path.join(root, file)
        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
                if target in content:
                    print(f"Found in {path}")
        except Exception:
            pass

