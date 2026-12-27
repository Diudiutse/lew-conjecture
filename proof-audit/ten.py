from six import initial
import subprocess
print([initial(10,3,h,v) for h,v in enumerate([308,298,288,277,266,254,242,229,216,203,189])],flush=True)
subprocess.run(['node','ten.js'],check=True)
