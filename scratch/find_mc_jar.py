import os

search_dir = "c:\\Users\\1\\AppData\\Roaming\\Hearth"
for root, dirs, files in os.walk(search_dir):
    for file in files:
        if file.endswith('.jar') and ('1.21.1' in file or 'client' in file):
            print(os.path.join(root, file))

