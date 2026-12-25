import sys,re
s=sys.stdin.buffer.read()
sys.stdout.buffer.write(b''.join(c*int(n) for c,n in re.findall(rb'([a-z])(\d+)',s)))
