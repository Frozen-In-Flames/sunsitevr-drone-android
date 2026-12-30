import zipfile,sys
OLD=b'appinventor.ai_arieshilton2000.SunSiteVRDrone_v2'
NEW=b'appinventor.ai_arieshilton2000.SunSiteVRDrone3'
def rd(d,i):
 r=s=0
 while True:
  b=d[i];i+=1;r|=(b&127)<<s
  if not b&128:return r,i
  s+=7
def enc(v):
 o=b''
 while True:
  b=v&127;v>>=7
  o+=bytes([b|128]) if v else bytes([b])
  if not v:return o
def parse(d):
 out=[];i=0
 while i<len(d):
  st=i;tag,i=rd(d,i);f,w=tag>>3,tag&7
  if w==0:v,i=rd(d,i);out.append([f,w,v,None])
  elif w==2:l,i=rd(d,i);out.append([f,w,d[i:i+l],None]);i+=l
  elif w==5:out.append([f,w,d[i:i+4],None]);i+=4
  elif w==1:out.append([f,w,d[i:i+8],None]);i+=8
  else:raise ValueError((f,w,st))
 return out
def build(fs):
 o=b''
 for f,w,v,_ in fs:
  o+=enc(f<<3|w)
  if w==0:o+=enc(v)
  elif w==2:o+=enc(len(v))+v
  else:o+=v
 return o
def fix_manifest(d):
 root=parse(d);el=parse(root[0][2])
 # children of element: field5? print structure via tags
 def walk(elem):
  fs=parse(elem)
  for x in fs:
   if x[0]==4 and x[1]==2:
    at=parse(x[2]);name=[a[2] for a in at if a[0]==2][0]
    for a in at:
     if a[0]==3 and name==b'package' and a[2]==OLD:a[2]=NEW
     if a[0]==3 and name==b'name' and a[2]==b'.Screen1':a[2]=OLD+b'.Screen1'
    x[2]=build(at)
   elif x[0]==5 and x[1]==2:
    node=parse(x[2])
    for n in node:
     if n[0]==1 and n[1]==2:
      try:n[2]=walk(n[2])
      except Exception:pass
    x[2]=build(node)
  return build(fs)
 root[0][2]=walk(root[0][2]);return build(root)
def fix_resources(d):
 root=parse(d)
 for x in root:
  if x[0]==2:
   pkg=parse(x[2])
   for a in pkg:
    if a[0]==2 and a[2]==OLD:a[2]=NEW
   x[2]=build(pkg)
 return build(root)
src,dst=sys.argv[1],sys.argv[2]
zin=zipfile.ZipFile(src);zout=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED)
for item in zin.infolist():
 if item.filename.startswith('META-INF/'):continue
 data=zin.read(item.filename)
 if item.filename=='base/manifest/AndroidManifest.xml':data=fix_manifest(data)
 if item.filename=='base/resources.pb':data=fix_resources(data)
 zout.writestr(item,data)
zout.close();print(dst)
