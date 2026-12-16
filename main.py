import os
import re
for name in os.listdir('/input'):
    out = open('/output/' + name[:-2] + 'out', 'w')
    for data in re.split(r'\d+', open('/input/' + name).read())[3::2]:
        w = data.find('\n', 1)
        data += '#' * w
        s = data.find('S')
        e = data.find('E')
        q = p = {e}
        d = 0
        while q and s not in q:
            q, p = {x + i for x in q for i in (1, -1, w, -w) if data[x + i] > '#'} - p, q
            d += 1
        print(q and d or -1, file=out)
