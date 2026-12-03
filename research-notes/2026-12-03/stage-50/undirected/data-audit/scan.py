import tarfile, hashlib, json, re, collections, pathlib
P=pathlib.Path(__file__).parent
F=P/'leading_4-19.tar.bz2'
report={'source':'https://paulbalduf.com/wp-content/uploads/2024/12/leading_4-19.tar.bz2','sha256':hashlib.sha256(F.read_bytes()).hexdigest(),'files':{},'valleys':[],'normalization_errors':[],'log_concavity_failures':[]}
with tarfile.open(F,'r:bz2') as tar:
 for m in tar:
  if not re.fullmatch(r'leading_\d+',m.name): continue
  loops=int(m.name.split('_')[1]); counts=collections.Counter(); rows=0
  for b in tar.extractfile(m):
   line=b.decode('ascii').strip()
   if not line: continue
   fields=[v.strip() for v in line.split(';')]; assert len(fields)>=5
   nickel,graph,aut,planar,coef=fields[:5]
   a=[int(x.strip()) for x in coef.split(',')]; rows+=1
   v=loops+2
   if a[0]!=0 or sum(a)!=3**v: report['normalization_errors'].append([m.name,nickel,v,sum(a),3**v])
   # Unimodal iff no increase after any strict decrease, including plateaux.
   falling=False; valley=False
   for x,y in zip(a,a[1:]):
    if y<x: falling=True
    if falling and y>x: valley=True
   if valley: report['valleys'].append([m.name,nickel,a])
   if any(a[i]*a[i]<a[i-1]*a[i+1] for i in range(1,len(a)-1)):
    counts['not_log_concave']+=1
    if len(report['log_concavity_failures'])<5: report['log_concavity_failures'].append([m.name,nickel,a])
   counts['planar']+=int(planar)
  report['files'][m.name]={'graphs':rows,**dict(counts)}
report['total_graphs']=sum(x['graphs'] for x in report['files'].values())
report['total_valleys']=len(report['valleys'])
(P/'results.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
print(json.dumps(report,indent=2))
