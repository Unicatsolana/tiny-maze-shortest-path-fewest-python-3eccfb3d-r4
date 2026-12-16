import os
import re
for name in os.listdir("/input"):
    file = open("/output/" + name[:-2] + 'out', 'w')
    for line in re.split(r'\d+', open("/input/" + name).read())[3::2]:
        w = line.find('\n', 1)
        line += '#' * w
        value = {line.find('E')}
        key = set()
        msg = 0
        while value and line.find('S') not in value:
            value, key = {index+type for index in value for type in (-1, 1, -w, w) if line[index+type] > '#'} - key, value
            msg += 1
        print(-1 if not value else msg, file=file)
