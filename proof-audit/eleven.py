from six import initial
import subprocess
print([initial(11,3,h,v) for h,v in enumerate([368,358,346,334,321,308,294,280,266,251,235,219])],flush=True)
subprocess.run(['node','eleven.js'],check=True)
