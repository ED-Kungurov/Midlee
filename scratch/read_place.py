import subprocess

res = subprocess.run(['javap', '-c', '-p', 'scratch/com/simibubi/create/infrastructure/worldgen/LayeredOreFeature.class'], capture_output=True, text=True)
lines = res.stdout.splitlines()
for line in lines[20:80]:
    print(line)

