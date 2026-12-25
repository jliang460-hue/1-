import os
SINGLE=[bytes([i]) for i in range(256)]
TO_SPACE=bytes.maketrans(b'abcdefghijklmnopqrstuvwxyz',b' '*26)
def decode(s):
    letters=s.translate(None,b'0123456789\n')
    counts=s.translate(TO_SPACE).split()
    single=SINGLE
    return b''.join(single[l]*int(c) for l,c in zip(letters,counts))+b'\n'
indir=os.environ.get('MAKEFUN_INPUT_DIR','/input')
outdir=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
try:
    name=os.listdir(indir)[0]
except Exception:
    name=None
if name:
    with open(os.path.join(indir,name),'rb') as f:
        s=f.read()
    os.makedirs(outdir,exist_ok=True)
    with open(os.path.join(outdir,name.rsplit('.',1)[0]+'.out'),'wb') as f:
        f.write(decode(s))
else:
    import sys
    sys.stdout.buffer.write(decode(sys.stdin.buffer.read()))
