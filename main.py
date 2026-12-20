import os
import re
d,=os.listdir('/input')
open('/output/'+d[:-2]+'out','w').write(str(sum(map(int,re.findall(r"took=(\d+)ms",open('/input/'+d).read())))))