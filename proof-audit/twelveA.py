import subprocess
from six import initial
print([initial(12,3,h,v) for h,v in enumerate([434,422,409,396,382,367,352,336,320,304,287,269,251])],flush=True)
subprocess.run(['node','-e',"""const run=require('./twelve.js')
for(let [r,u] of [[98,113],[86,97],[76,85],[24,28],[22,23],[21,21],[29,30],[31,33],[34,36]])run(r,u,r>=34?2:3)"""],check=True)
