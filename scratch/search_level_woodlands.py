import gzip
import re

with open('saves/New World/level.dat', 'rb') as f:
    decompressed = gzip.decompress(f.read())

matches = set(re.findall(rb'woodlands:[a-z0-9_\-\./]+', decompressed))
print('Total woodlands matches in level.dat:', len(matches))
for m in sorted(matches):
    print(' ', m.decode('utf-8', errors='ignore'))
