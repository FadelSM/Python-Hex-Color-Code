import re

n = int(input())
lines = [input() for _ in range(n)]

pattern = r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?'  # 3 or 6 hex digits

matches = []
for line in lines:
    line = line.strip()
    if line.startswith('#') and not ':' in line:
        continue  # skip selectors like #BED {
    matches.extend(re.findall(pattern, line))

for m in matches:
    print(m)
