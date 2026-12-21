"""TWRP ramdisk + rebuilt kernel + stock dtb = boot test image. Host-side only: never talks to a tablet."""
import sys,struct,hashlib,subprocess
from pathlib import Path
R=Path('/media/sdtown/Android/t40'); D=R/'cp10/x/reproduce'; sys.path.insert(0,str(D))
from cpio_boot_utils import cpio_from_boot
src=R/'out2/TWRP-3.7.0_11-T40Pro-ROW-T1A1.img'; k=(R/'kernel/out-t40k/arch/arm64/boot/Image').read_bytes()
x,es=cpio_from_boot(src); raw0=src.read_bytes(); ps=2048
ks,_,rs=struct.unpack_from('<3I',raw0,8); off=ps+(ks+ps-1)//ps*ps; gz=raw0[off:off+rs]; assert gz[:2]==b'\x1f\x8b'
h=bytearray(x['header']); struct.pack_into('<I',h,8,len(k)); dg=hashlib.sha1()
for b in (k,gz,b'',b'',x['dtb']): dg.update(b); dg.update(struct.pack('<I',len(b)))
h[576:608]=dg.digest()+b'\0'*12; raw=bytearray(h)
for b in (k,gz,x['dtb']): raw+=b; raw+=b'\0'*(-len(raw)%ps)
out=R/'out-twrp/TWRP-3.7.0_11-T40Pro-T1A1-k4.14.357.img'; out.write_bytes(raw)
fp='Teclast/T40Pro_ROW/T40Pro_ROW:11/RP1A.201005.001/20210924:user/release-keys'
subprocess.run([sys.executable,str(D/'avbtool.py'),'add_hash_footer','--image',str(out),'--partition_size','67108864','--partition_name','boot','--algorithm','SHA256_RSA4096','--key',str(Path.home()/'.android-keys/t40-boot-rsa4096.pem'),'--prop','com.android.build.boot.fingerprint:'+fp,'--prop','com.android.build.boot.os_version:11'],check=True)
y,got=cpio_from_boot(out); assert got==es and y['k']==k and y['dtb']==x['dtb'] and out.stat().st_size==67108864
print(hashlib.sha256(out.read_bytes()).hexdigest(),out,len(raw))
