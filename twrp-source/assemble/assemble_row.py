"""Assemble the T40 Pro ROW (T1A1) TWRP image. Host-side only: never talks to a tablet."""
import sys,json,hashlib,struct,gzip,subprocess,re,io,tarfile,argparse
from pathlib import Path
ap=argparse.ArgumentParser()
for a in ('stock-boot','product-out','helper','key','output'): ap.add_argument('--'+a,type=Path,required=True)
a=ap.parse_args(); R=Path('/media/sdtown/Android/t40'); D=R/'cp10/x/reproduce'; sys.path.insert(0,str(D))
from cpio_boot_utils import parse_cpio,pack_cpio,unpack_boot,cpio_from_boot
sys.path.insert(0,str(R)); from elfinfo import elf
sha=lambda b:hashlib.sha256(b).hexdigest()
m=json.loads((D/'inputs-manifest.json').read_text())
tpl=(D/'ramdisk-template.cpio').read_bytes(); assert sha(tpl)==m['files']['ramdisk-template.cpio']['sha256']
es=parse_cpio(tpl); f={e['name']:e for e in es}
x,se=cpio_from_boot(a.stock_boot); stock={e['name']:e for e in se}
ref=tarfile.open(D/'native-artifacts-v53.tar.gz')
iface=lambda i:(sorted(i['needed']),i['soname'],{e['symbol'] for e in i['exports']})
report={'native':{},'interface_notes':[]}
for n,v in json.loads((D/'native-output-map.json').read_text()).items():
    p=next((a.product_out/c for c in v['fresh_output_candidates'] if (a.product_out/c).is_file()),None)
    assert p,f'not built: {n}'
    data=p.read_bytes(); assert data[:4]==b'\x7fELF' and not f[n]['data'],n
    old=ref.extractfile('artifacts/'+n).read(); assert data[4]==old[4] and data[18:20]==old[18:20],n
    i,j=elf(data),elf(old)
    if iface(i)!=iface(j): report['interface_notes'].append({'file':n,'needed+':sorted(set(i['needed'])-set(j['needed'])),'needed-':sorted(set(j['needed'])-set(i['needed'])),'exports_lost':sorted({e['symbol'] for e in j['exports']}-{e['symbol'] for e in i['exports']})[:10]})
    report['native'][n]={'sha256':sha(data),'same_as_cp10':data==old}; f[n]['data']=data
helper=a.helper.read_bytes(); assert helper[:4]==b'\x7fELF'; f['init']['data']=helper
init=bytearray(stock['system/bin/init']['data'])
for p in m['patches']:
    off=int(p['offset'],16); assert struct.unpack_from('<I',init,off)[0]==int(p['before'],16); struct.pack_into('<I',init,off,int(p['after'],16))
assert sha(init)==m['patched_init_expected_sha256']; f['system/bin/init']['data']=bytes(init)
pr=f['prop.default']['data'].decode()
pr=pr.replace('T40Pro_EEA','T40Pro_ROW').replace('T40 Pro_EEA','T40 Pro_ROW')
f['prop.default']['data']=pr.encode()  # ro.t40.build keeps "-native-crypto-": the key helpers check it
for n in ('init.recovery.ums512_1h10.rc',): f[n]['data']=f[n]['data'].replace(b'T1B1',b'T1A1')
left=[n for n,e in f.items() if b'T40Pro_EEA' in e['data']]; report['EEA_left']=left
report['stock_elf_not_same_as_template']=[n for n,e in f.items() if n in stock and stock[n]['data'][:4]==b'\x7fELF' and n not in report['native'] and n!='system/bin/init' and e['data']!=stock[n]['data']]
# symbol audit
cache={}
def I(n):
    if n not in cache: cache[n]=elf(f[n]['data'])
    return cache[n]
aud=[]
for root in json.loads((D/'primary-audit-roots.json').read_text()):
    nodes,q,lib={root},[root],[]
    while q:
        for d in I(q.pop())['needed']:
            k='system/lib64/'+d
            if k not in f: lib.append(d)
            elif k not in nodes: nodes.add(k); q.append(k)
    prov={e['symbol'] for k in nodes|{'system/bin/linker64'} for e in I(k)['exports']}
    miss=sorted({u['symbol'] for k in nodes for u in I(k)['undefined']}-prov)
    aud.append({'root':root,'libs':len(nodes),'missing_libs':lib,'missing_symbols':miss})
report['audit']=aud; ok=all(not r['missing_libs'] and not r['missing_symbols'] for r in aud); report['ELF']='PASS' if ok else 'FAIL'
a.output.mkdir(parents=True,exist_ok=True); (a.output/'report.json').write_text(json.dumps(report,indent=1))
assert ok,json.dumps([r for r in aud if r['missing_libs'] or r['missing_symbols']])[:3000]
h=bytearray(x['header']); gz=gzip.compress(pack_cpio(es),9,mtime=0); struct.pack_into('<I',h,16,len(gz))
assert x['hv']==2 and x['ps']==2048 and not x['ss'] and not x['recsz']
dg=hashlib.sha1()
for b in (x['k'],gz,b'',b'',x['dtb']): dg.update(b); dg.update(struct.pack('<I',len(b)))
h[576:608]=dg.digest()+b'\0'*12; raw=bytearray(h)
for b in (x['k'],gz,x['dtb']): raw+=b; raw+=b'\0'*(-len(raw)%2048)
assert len(raw)<67108864-65536
out=a.output/'TWRP-3.7.0_11-T40Pro-ROW-T1A1.img'; out.write_bytes(raw)
avb=[sys.executable,str(D/'avbtool.py')]; fp='Teclast/T40Pro_ROW/T40Pro_ROW:11/RP1A.201005.001/20210924:user/release-keys'
subprocess.run(avb+['add_hash_footer','--image',str(out),'--partition_size','67108864','--partition_name','boot','--algorithm','SHA256_RSA4096','--key',str(a.key),'--prop','com.android.build.boot.fingerprint:'+fp,'--prop','com.android.build.boot.os_version:11'],check=True)
y,got=cpio_from_boot(out); assert got==es and y['k']==x['k'] and y['dtb']==x['dtb'] and out.stat().st_size==67108864
print(subprocess.run(avb+['info_image','--image',str(out)],capture_output=True,text=True,check=True).stdout)
print('ELF',report['ELF'],'| built',len(report['native']),'| same bytes as CP10',sum(v['same_as_cp10'] for v in report['native'].values()),'| notes',len(report['interface_notes']),'| EEA left',left,'| stock diffs',report['stock_elf_not_same_as_template'])
print(sha(out.read_bytes()),out)
