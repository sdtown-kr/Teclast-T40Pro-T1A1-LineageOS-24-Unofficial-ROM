"""Build the TWRP installable ROM ZIP. usage: mkzip.py <out-rom dir> <twrp.img> <version> <out.zip>"""
import sys,zipfile,hashlib,os
R,TW,V,O=sys.argv[1:5]; H=os.path.dirname(os.path.abspath(__file__)); G=1<<30
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        while b:=f.read(1<<22): h.update(b)
    return h.hexdigest()
S=R+'/super-los24.raw.img'; n=os.path.getsize(S); k=(n+G-1)//G
info={'VERSION':V,'SUPER_SIZE':n,'SOCKO_SIZE':os.path.getsize(R+'/socko_b.img'),'BOOT_SIZE':os.path.getsize(R+'/boot_b.img'),
 'DTBO_SHA':'ea8a235100f1716a2f1064d3c01ecd24b9d49d1e0f0aeebe3436b731cc84365d','SUPER_SHA':sha(S),'SOCKO_SHA':sha(R+'/socko_b.img'),'BOOT_SHA':sha(R+'/boot_b.img'),'TWRP_SHA':sha(TW)}
D=(2026,12,21,0,0,0)
with zipfile.ZipFile(O,'w',zipfile.ZIP_DEFLATED,allowZip64=False,compresslevel=6) as z:
    def add(name,src,off=0,cnt=None):
        zi=zipfile.ZipInfo(name,D); zi.compress_type=zipfile.ZIP_DEFLATED; zi.external_attr=0o755<<16; zi.file_size=cnt or os.path.getsize(src)
        with open(src,'rb') as f, z.open(zi,'w') as w:
            f.seek(off); left=zi.file_size
            while left: b=f.read(min(left,1<<22)); w.write(b); left-=len(b)
    for x in ('update-binary','updater-script'): add('META-INF/com/google/android/'+x,f'{H}/zip/META-INF/com/google/android/{x}')
    z.writestr(zipfile.ZipInfo('t40/info',D),''.join(f'{a}="{b}"\n' for a,b in info.items())+f'SUPER_PARTS="{" ".join(map(str,range(k)))}"\n')
    add('t40/boot_a.img',TW); add('t40/boot_b.img',R+'/boot_b.img'); add('t40/socko_b.img',R+'/socko_b.img')
    for i in range(k): add(f't40/super.{i}',S,i*G,min(G,n-i*G))
print(os.path.getsize(O),O)
