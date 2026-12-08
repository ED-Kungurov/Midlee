import zipfile

jar = r'c:\Users\1\AppData\Roaming\Hearth\meta\libraries\net\minecraft\client\1.21.1-20240808.144430\client-1.21.1-20240808.144430-extra.jar'
with zipfile.ZipFile(jar) as z:
    for name in sorted(z.namelist()):
        if 'tags/item' in name and 'armor' in name:
            print(name)

