import zipfile
import re

jar = 'mods/stoneycore-neoforge-1.21.1-1.2.0.jar'
with zipfile.ZipFile(jar) as z:
    for name in z.namelist():
        if name.endswith('.class'):
            content = z.read(name)
            # find all strings matching [a-z0-9_]+:[a-z0-9_/]+
            matches = re.findall(rb'[a-z0-9_]+:[a-z0-9_/\.]+', content)
            for m in set(matches):
                if b'structure' in m or b'forge' in m:
                    print(f"{name}: {m.decode('utf-8', errors='ignore')}")

