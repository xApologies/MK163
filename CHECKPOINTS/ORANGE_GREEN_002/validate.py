"""Validate cumulative002 source fidelity, routes, scores and scoped continuity."""
from pathlib import Path
import csv,io,json,hashlib,re,subprocess,difflib
from decimal import Decimal
from urllib.parse import unquote
R=Path(__file__).resolve().parents[2];C=Path(__file__).resolve().parent
G='C:/Users/rando/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe'
def git(*a):return subprocess.check_output([G,*a],cwd=R)
def text(p):return p.read_text(encoding='utf-8-sig')
def obj(p):return json.loads(text(p))
checks=0;errors=[]
def ck(ok,label):
 global checks
 checks+=1
 if not ok:errors.append(label)
e=obj(C/'EXPECTED_CHANGES.json');B=e['baseline'];files=e['files']
S=R/'PROVENANCE/WORKSHOP/ORANGE_GREEN_002';mapping=obj(S/'SOURCE_MAP.json');manifest=obj(S/'ORIGINAL/manifest.json')['files']
ck(len(mapping['files'])==22 and len(manifest)==21,'source member counts')
for f in mapping['files']:
 data=(R/f['target']).read_bytes();h=hashlib.sha256(data).hexdigest()
 ck((h,len(data))==(f['sha256'],f['bytes']),'preserved bytes '+f['member'])
 if f['member'] in manifest:ck((h,len(data))==(manifest[f['member']]['sha256'],manifest[f['member']]['bytes']),'manifest '+f['member'])
 staged=subprocess.run([G,'show',':'+f['target']],cwd=R,capture_output=True)
 if staged.returncode==0:ck(staged.stdout==data,'indexed source bytes '+f['target'])
ck(sum(f['reused'] for f in mapping['files'])==3,'three identical references reused')
owners=obj(C/'OWNER_MAP.json')
for name,p in owners.items():
 source=text(S/'ORIGINAL/canon'/name).strip()
 if name.startswith('06'):
  source=source.replace('approximately 13.93; prior 13.94 was rounded estimate','13.92 when rounded to two decimal places; the source’s 13.93 approximation and prior 13.94 estimate remain preserved as historical approximations')
 ck(source in text(R/p),'full canon record preserved '+name)
# Tables: no reliance on claimed totals.
t=text(R/owners['04_ACCORD_REGISTRY_RESULT.md'])
off=[int(x) for x in re.findall(r'^\|\s*\d+\s*\|[^\n]*\|\s*(\d+)\s*\|$',t,re.M)]
support=[];healing=[]
for line in text(R/owners['05_KAIRA_CERTIFICATIONS.md']).splitlines():
 if re.match(r'^\|\d{2}\|',line):
  p=line.strip('|').split('|');support.append(int(p[2]));healing.append(int(p[4]))
for label,vec,total,rank in [('illi',off,54,4),('Support',support,77,5),('Helkir',healing,80,6)]:
 ck(len(vec)==13 and all(1<=s<=7 for s in vec) and sum(vec)==total and sum(vec)//13==rank,label+' score array')
# Graph/CSV and companion checksums.
D=S/'ORIGINAL/references/D06/MK163_D06_ATLAS_001/data';graph=obj(D/'dungeon_graph.json')
nodes={n['node_id']:n for n in graph['nodes']};edges={x['edge_id']:x for x in graph['edges']}
ck(len(nodes)==240 and len(edges)==499,'D06 topology sizes')
for row in csv.DictReader(io.StringIO(text(D/'nodes.csv'))):
 for key in ['x_mi','y_mi','depth_mi']:ck(float(row[key])==nodes[row['node_id']][key],'node '+row['node_id']+' '+key)
for row in csv.DictReader(io.StringIO(text(D/'edges.csv'))):
 edge=edges[row['edge_id']]
 for key in ['source','target']:ck(row[key]==edge[key],'edge endpoints '+row['edge_id'])
 ck(float(row['modeled_centerline_mi'])==edge['modeled_centerline_mi'],'edge distance '+row['edge_id'])
 ck(json.loads(row['geometry_xyz_mi'])==edge['geometry_xyz_mi'],'edge polyline '+row['edge_id'])
h=hashlib.sha256((D/'dungeon_graph.json').read_bytes()).hexdigest()
comp=S/'ORIGINAL/references/D06/MK163_BLUE_DOMAIN_COMPANION_001/companions/D06'
ck(h in text(comp/'COMPANION.md')[:10000],'companion header graph hash')
count=0
for p in (comp/'data').glob('*.csv'):
 for row in csv.DictReader(io.StringIO(text(p))):
  ck(row['source_graph_sha256']==h,'companion source hash '+str(count));count+=1
ck(count==774,'companion rows')
pairs=[('R001','R013'),('R013','O002'),('O002','O020'),('O020','Y003'),('R001','R009'),('R009','R011'),('R011','R017')]
route=[]
for a,b in pairs:
 matches=[x for x in edges.values() if {x['source'],x['target']}=={a,b}]
 ck(len(matches)==1,'route edge '+a+' '+b)
 route.append(matches[0])
distance=sum(Decimal(str(x['modeled_centerline_mi'])) for x in route)*2
ck(distance==Decimal('13.924806'),'exact round trip')
ck(distance.quantize(Decimal('0.01'))==Decimal('13.92'),'decimal display correction')
ck(round(max(nodes[n]['depth_mi'] for pair in pairs for n in pair),2)==3.84,'maximum route node depth')
ck(all(not n.startswith('G') for pair in pairs for n in pair),'no Green stratum entered')
ck(nodes['R017']['stratum']=='Red','R017 Red stratum')
# Relative schedule continuity and categories.
intervals=[];totals={k:0 for k in ['sleep','rest','descent','ascent','exploration','harvesting']}
for line in text(R/owners['06_D06_EXPEDITION.md']).splitlines():
 m=re.fullmatch(r'\|(\d)\|(\d+)–(\d+)\|([^|]+)\|',line)
 if not m:continue
 day,start,end=map(int,m.groups()[:3]);activity=m[4]
 ck(1<=day<=3 and 0<=start<end<=31,'relative day bounds')
 intervals.append(((day-1)*31+start,(day-1)*31+end))
 cat='sleep' if 'Sleep' in activity else 'rest' if 'Meal' in activity else 'descent' if ('descent' in activity or 'Orange traversal' in activity) else 'ascent' if 'ascent' in activity else 'exploration' if 'Explore' in activity else 'harvesting'
 totals[cat]+=end-start
ck(len(intervals)==22 and intervals[0][0]==9 and intervals[-1][1]==89,'80-hour endpoints')
ck(all(a[1]==b[0] for a,b in zip(intervals,intervals[1:])),'no time gaps or overlaps')
ck(totals==dict(sleep=18,rest=7,descent=18,ascent=14,exploration=8,harvesting=15),'schedule hour categories')
# Protected prior chronology and core authorities.
lp='CONTINUITY/BOOK_ORANGE_RUNNING_DAY_LEDGER.md'
old=git('show',B+':'+lp).decode('utf-8').replace('\r\n','\n');new=text(R/lp)
getrows=lambda t:re.findall(r'^\| \d+ \|[^\n]*',t,re.M)
ck(getrows(old)==getrows(new) and len(getrows(new))==164,'all164 absolute ledger rows unchanged')
for p in ['WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/KAIRA_FIRST_SUPPORT_CERTIFICATION.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/INSTITUTIONS/ACCORD_REGISTRY_EXAMINATIONS.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/ASTRONOMY/STARSCAPE_AND_CALENDAR.md','BOOKS/ORANGE/ARCS/ARC_003/ARC.md','BOOKS/ORANGE/ARCS/ARC_005/ARC.md','BOOKS/ORANGE/ARCS/ARC_007/ARC.md']:
 ck(git('show',B+':'+p).decode('utf-8').replace('\r\n','\n')==text(R/p),'protected prior owner '+p)
linkcount=0
for p,status in files.items():
 path=R/p;ck(path.exists() or path==C/'VALIDATION.json','expected path '+p)
 if not path.exists() or path.suffix!='.md' or p.startswith('PROVENANCE/WORKSHOP/ORANGE_GREEN_002/'):continue
 t=text(path)
 if status=='M':
  before=git('show',B+':'+p).decode('utf-8').replace('\r\n','\n')
  added='\n'.join(line[1:] for line in difflib.unified_diff(before.splitlines(),t.splitlines()) if line.startswith('+') and not line.startswith('+++'))
 else:added=t
 if not p.startswith('CHECKPOINTS/'):
  ck(not re.search(r'\b(Kira|Illi|Aina|Daelith|Veilith)\b',added),'protected spelling '+p)
  ck(all(int(d) in [1,2,3,905,1800,1801] for d in re.findall(r'\bDay\s+(\d+)',added)),'no new absolute dates '+p)
 for href in re.findall(r'\]\(([^)]+)\)',added):
  if '://' in href or href.startswith('#'):continue
  target=(path.parent/unquote(href.split('#')[0])).resolve()
  ck(target.exists() or target==C/'VALIDATION.json','link '+p+' -> '+href);linkcount+=1
  if target.exists():
   parent=R
   for part in target.relative_to(R).parts:
    ck(part in [q.name for q in parent.iterdir()],'case-sensitive link '+href);parent=parent/part
for p in ['BOOKS/ORANGE/BOOK_MACRO_OUTLINE.md','BOOKS/ORANGE/ARCS/ARC_006/ARC.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/HOSTILE_ORGANIZATIONS/CARTELS.md','WORLD_CLOCK/L4_NARRATIVE_REALIZATION/ANTAGONIST_VISIBILITY.md']:
 ck(not re.search(r'(?:Yellow-ranked[^\n]{0,30}lower|lower.noble informant)',text(R/p)),'informant upper nobility '+p)
actual=set(git('diff','--name-only',B).decode().splitlines());staged=set(git('diff','--cached','--name-only').decode().splitlines())
ck(actual<=set(files) and staged<=set(files),'scoped changes only')
ck(not git('diff','--name-only','--diff-filter=D',B).strip(),'no file deletions')
ck(not any(p.startswith(('_art/','_inbox/','BOOKS/RED/','WORLD_CLOCK/L1_FANTASY/','WORLD_CLOCK/L2_WORLD_CIVILIZATION/INSTITUTIONS/BLACKSTONE')) for p in actual),'unrelated protected paths unchanged')
ck(obj(C/'STRUCTURAL_VALIDATION.json')['status']=='PASS','existing structural validation')
ck(subprocess.run([G,'diff','--check',B],cwd=R,capture_output=True).returncode==0,'git diff whitespace')
report=dict(status='PASS' if not errors else 'FAIL',checks=checks,failures=errors,baseline=B,source_members=22,publisher_hashes=21,reused_assets=3,score_totals=[sum(off),sum(support),sum(healing)],d06_graph_sha256=h,route_miles=str(distance),companion_hash_rows=count,relative_schedule_hours=totals,absolute_ledger_rows_preserved=164,relative_links_checked=linkcount,limits='No new absolute dates or investigation beyond tea-party opening; environment proposed; upstream native-access and existing Yellow restoration dependency remain OPEN.')
(C/'VALIDATION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
