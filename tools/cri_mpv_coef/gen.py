# Writes src/CRI/mpv_coef.c (agent c5): the three block decoders, their 256-way switches generated
# from the MPEG-1 DCT coefficient VLC table (codes that fit in the 8-bit look-ahead are decoded
# together, in the order the file has them: cases without an end of block from 0xFF down, then
# the ones that end the block, from 0xFF down).
import sys, os
BS = chr(92)
VLC = {
 '11':(0,1), '011':(1,1), '0100':(0,2), '0101':(2,1), '00101':(0,3), '00111':(3,1), '00110':(4,1),
 '000110':(1,2), '000111':(5,1), '000101':(6,1), '000100':(7,1),
 '0000110':(0,4), '0000100':(2,2), '0000111':(8,1), '0000101':(9,1),
}
def decode(b):
    s=format(b,'08b'); p=0; out=[]; eob=False
    while True:
        if s[p:p+2]=='10': p+=2; eob=True; break
        hit=None
        for c,(r,l) in VLC.items():
            if s.startswith(c,p) and p+len(c)+1<=8: hit=(c,r,l)
        if not hit: break
        c,r,l=hit; out.append((r,l,int(s[p+len(c)]))); p+=len(c)+1
    return tuple(out),p,eob
def cases(q, ind='        '):
    groups={}; order=[]
    for b in range(255,-1,-1):
        if b<8: key=('long',(b if b<2 else (2 if b<4 else 4)))
        elif 0x20<=b<0x28: key=('tab9',)
        else: key=decode(b)
        if key not in groups: groups[key]=[]; order.append(key)
        groups[key].append(b)
    iseob=lambda k: k[0] not in ('long','tab9') and k[2]
    out=[]
    for k in [k for k in order if not iseob(k)]+[k for k in order if iseob(k)]:
        labs=['case 0x%02X:'%b for b in sorted(groups[k],reverse=True)]
        for j in range(0,len(labs),8): out.append(ind+' '.join(labs[j:j+8]))
        i2=ind+'    '
        if k[0]=='long':
            out.append(i2+{0:'MPV_LONG0',1:'MPV_LONG1',2:'MPV_LONG2',4:'MPV_LONGESC'}[k[1]]+'(w, %s)'%q); out.append(i2+'continue;')
        elif k[0]=='tab9':
            out.append(i2+'MPV_LONGTAB9(w, %s)'%q); out.append(i2+'continue;')
        else:
            coefs,n,eob=k
            for r,l,sg in coefs: out.append(i2+'MPV_COEF_%s(%d, %d, %d)'%(q,r,l,sg))
            out.append(i2+'MPV_SKIP(%d)'%n)
            out.append(i2+('break;' if eob else 'continue;'))
    return '\n'.join(out)+'\n'
def macro(name, body):
    lines=body.strip('\n').split('\n')
    w=max(56,max(len(l) for l in lines)+2, len('#define '+name)+2)
    res=[('#define '+name).ljust(w)+BS]
    for i,l in enumerate(lines):
        res.append(l if i==len(lines)-1 else l.ljust(w)+BS)
    return '\n'.join(res)+'\n\n'
src=os.path.join(os.path.dirname(os.path.abspath(__file__)),'parts')
part=lambda n: open(os.path.join(src,n)).read()
M=part('macros.txt')
# macros.txt: blocks "@NAME\n body..." separated by blank-line-free blocks ending at next '@' or EOF
macros=''
for blk in M.split('\n@')[1:] if M.startswith('@') is False else ('\n'+M).split('\n@')[1:]:
    name,body=blk.split('\n',1)
    if name.startswith('!'):
        macros+=name[1:]+'\n'+body.rstrip('\n')+'\n\n'
    else:
        macros+=macro(name,body)
text=part('header.txt')+macros
ONLY=os.environ.get('ONLY','123')
if '1' in ONLY: text+=part('fn1.txt').replace('@CASES@',cases('P'))
if '2' in ONLY: text+=part('fn2.txt').replace('@CASES@',cases('I','            '))
if '3' in ONLY: text+=part('fn3.txt').replace('@CASES@',cases('I'))
out=sys.argv[1] if len(sys.argv)>1 else 'src/CRI/mpv_coef.c'
open(out,'wb').write(text.replace('\r','').replace('\n','\r\n').encode())
