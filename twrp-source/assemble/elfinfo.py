"""Dynamic-symbol reader on top of binutils readelf."""
import subprocess,tempfile,re
def elf(data):
    with tempfile.NamedTemporaryFile() as t:
        t.write(data); t.flush()
        o=subprocess.run(['readelf','-W','-d','--dyn-syms',t.name],capture_output=True,text=True,env={'LC_ALL':'C','PATH':'/usr/bin:/bin'}).stdout
    need=re.findall(r'\(NEEDED\).*?\[(.*?)\]',o); so=re.search(r'\(SONAME\).*?\[(.*?)\]',o); und=[];exp=[]
    for l in re.sub(r'<OS specific>: *\d+','IFUNC',o).splitlines():
        p=l.split()
        if len(p)>=8 and re.fullmatch(r'\d+:',p[0]):
            name=re.split('@',p[7])[0]
            if p[6]=='UND':
                if p[4]!='WEAK': und.append({'symbol':name})
            elif p[4] in('GLOBAL','WEAK','UNIQUE') and p[5] in('DEFAULT','PROTECTED'): exp.append({'symbol':name})
    return {'needed':need,'soname':so and so.group(1),'undefined':und,'exports':exp}
