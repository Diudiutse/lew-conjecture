from six import initial
import subprocess
print([initial(8,3,h,x) for h,x in enumerate([203,196,188,180,172,163,154,144,135])],flush=True)
subprocess.run(['node','eight.js'],check=True)
