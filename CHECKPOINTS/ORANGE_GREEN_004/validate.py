"""Cumulative004: source, numerical, continuity and scope validation."""
from pathlib import Path
import csv,io,json,hashlib,re,subprocess,difflib,math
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
S=R/'PROVENANCE/WORKSHOP/ORANGE_GREEN_004';mapping=obj(S/'SOURCE_MAP.json');mapped={f['member']:R/f['target'] for f in mapping['files']}
manifest=obj(mapped['manifest.json'])['files'];ck(len(manifest)==35 and len(mapped)==36,'sourcecounts')
hashpool=set()
for f in mapping['files']:
 b=(R/f['target']).read_bytes();h=hashlib.sha256(b).hexdigest();hashpool.add(h)
 ck((h,len(b))==(f['sha256'],f['bytes']),'sourcebytes '+f['member'])
 if f['member'] in manifest:ck((h,len(b))==(manifest[f['member']]['sha256'],manifest[f['member']]['bytes']),'manifest '+f['member'])
 indexed=subprocess.run([G,'show',':'+f['target']],cwd=R,capture_output=True)
 if indexed.returncode==0:ck(indexed.stdout==b,'indexed sourcebytes '+f['member'])
ck(sum(f['reused'] for f in mapping['files'])==20,'20 exact reuses')
for f in obj(R/'PROVENANCE/WORKSHOP/ORANGE_GREEN_002/SOURCE_MAP.json')['files']:
 b=(R/f['target']).read_bytes();ck(hashlib.sha256(b).hexdigest()==f['sha256'],'002 original retained '+f['member']);hashpool.add(f['sha256'])
for n in ['provenance/003/manifest.json','provenance/002_manifest_historical.json']:
 historical=obj(mapped[n])['files']
 for p,v in historical.items():ck(v['sha256'] in hashpool,'historical manifest recoverable '+n+' '+p)
owners=obj(C/'OWNER_MAP.json')
def src(prefix):return next(p for n,p in mapped.items() if n.startswith('canon/'+prefix))
for i in ['01','07','08','09']:
 original=text(src(i)).strip()
 if i=='01':original=original.replace('a abecca','an abecca')
 ck(original in text(R/owners[i]),'complete canon '+i)
tea=text(src('02')).split('## Revision 003 — Regional Tea Rings and maternal circles',1)[1].strip()
ck(tea in text(R/owners['02']),'complete tea-ring addition')
oldtea=git('show',B+':'+owners['02']).decode('utf-8').replace('\r\n','\n')
ck(oldtea.strip() in text(R/owners['02']),'prior full tea owner retained')
for i in ['03','04','05','06']:
 p=owners[i];ck(text(R/p)==git('show',B+':'+p).decode('utf-8').replace('\r\n','\n'),'unchanged active '+i)
 ck(src(i).read_bytes()==(R/next(f['target'] for f in obj(R/'PROVENANCE/WORKSHOP/ORANGE_GREEN_002/SOURCE_MAP.json')['files'] if f['member'].startswith('canon/'+i))).read_bytes(),'unchanged original '+i)
paragraphs=text(src('10')).splitlines()[1:6]
destinations=['WORLD_CLOCK/L3_CHARACTERS_EVENTS/CHARACTERS/NYX.md','WORLD_CLOCK/L3_CHARACTERS_EVENTS/CHARACTERS/KAIRA.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/CURRENCY_AND_COMMODITY_EXCHANGE.md',None,'WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/ARMOR_AND_CHAINMAIL_PRICES.md']
for paragraph,p in zip(paragraphs,destinations):
 if p:ck(paragraph in text(R/p),'full character/economy paragraph '+p)
# Quantitative territory checks, not new footprint selections.
shares=[[27,33,40],[11,13,16,18,20,22],[11,13,16,18,20,22]];radii=[80,130,200]
gross=[20106.19,53092.92,125663.71];listed=[[5428.67,6635.04,8042.48],[5840.22,6902.08,8494.87,9556.72,10618.58,11680.44],[13823.01,16336.28,20106.19,22619.47,25132.74,27646.02]]
for radius,ss,gg,rr in zip(radii,shares,gross,listed):
 ck(sum(ss)==100,'shares100 '+str(radius));ck(round(math.pi*radius**2,2)==gg,'grossarea '+str(radius))
 for s,a in zip(ss,rr):ck(round(math.pi*radius**2*s/100,2)==a,'rankarea '+str(radius)+' '+str(s))
ck(radii[1]-radii[0]==50 and radii[2]-radii[1]==70,'radiusincrements')
ck(max(27/11,33/13,40/16)==33/13,'strict net ratio')
territory=text(R/owners['07']);ck('provisional' in territory and 'City65' in territory and 'N_capital>N_large' in territory,'net and footprint boundaries')
# Scores and retained D06 mechanical checks.
off=[int(x) for x in re.findall(r'^\|\s*\d+\s*\|[^\n]*\|\s*(\d+)\s*\|$',text(R/owners['04']),re.M)]
su=[];he=[]
for line in text(R/owners['05']).splitlines():
 if re.match(r'^\|\d{2}\|',line):p=line.strip('|').split('|');su.append(int(p[2]));he.append(int(p[4]))
for vec,total,rank in [(off,54,4),(su,77,5),(he,80,6)]:ck(len(vec)==13 and sum(vec)==total and sum(vec)//13==rank,'score '+str(total))
graphpath=mapped['references/D06/MK163_D06_ATLAS_001/data/dungeon_graph.json'];graph=obj(graphpath);h=hashlib.sha256(graphpath.read_bytes()).hexdigest()
edges=graph['edges'];nodes={x['node_id']:x for x in graph['nodes']};pairs=[('R001','R013'),('R013','O002'),('O002','O020'),('O020','Y003'),('R001','R009'),('R009','R011'),('R011','R017')]
length=Decimal(0)
for a,b in pairs:
 matches=[x for x in edges if {x['source'],x['target']}=={a,b}];ck(len(matches)==1,'D06 route '+a+b);length+=Decimal(str(matches[0]['modeled_centerline_mi']))*2
ck(length==Decimal('13.924806') and length.quantize(Decimal('.01'))==Decimal('13.92'),'distance')
ck(all(not n.startswith('G') for pair in pairs for n in pair),'noGreenstratum')
ck(round(max(nodes[n]['depth_mi'] for pair in pairs for n in pair),2)==3.84,'route depth')
count=0
for n,p in mapped.items():
 if 'companions/D06/data/' in n:
  for row in csv.DictReader(io.StringIO(text(p))):ck(row['source_graph_sha256']==h,'companionhash '+str(count));count+=1
ck(count==774,'companion774')
times=[];duration=0
for line in text(R/owners['06']).splitlines():
 m=re.fullmatch(r'\|(\d)\|(\d+)–(\d+)\|([^|]+)\|',line)
 if m:
  d,a,b=map(int,m.groups()[:3]);times.append(((d-1)*31+a,(d-1)*31+b));duration+=b-a
ck(len(times)==22 and times[0][0]==9 and times[-1][1]==89 and duration==80,'relative80h')
ck(all(a[1]==b[0] for a,b in zip(times,times[1:])),'continuous relative schedule')
# Existing narrative and general mechanics preserved.
lp='CONTINUITY/BOOK_ORANGE_RUNNING_DAY_LEDGER.md';before=git('show',B+':'+lp).decode('utf-8');after=text(R/lp)
row=lambda t:re.findall(r'^\| \d+ \|[^\r\n]*',t,re.M)
ck(row(before)==row(after) and len(row(after))==164,'164 prior dated rows unchanged')
protected=['BOOKS/ORANGE/ARCS/ARC_003/ARC.md','BOOKS/ORANGE/ARCS/ARC_006/ARC.md','BOOKS/ORANGE/ARCS/ARC_007/ARC.md','WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ORANGE_YELLOW_EXPEDITION_AND_BINDING.md','WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/KAIRA_FIRST_SUPPORT_CERTIFICATION.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/INSTITUTIONS/ACCORD_REGISTRY_EXAMINATIONS.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/ASTRONOMY/STARSCAPE_AND_CALENDAR.md','WORLD_CLOCK/L1_FANTASY/GENESIS_SYSTEMS_PLANNING.md']
for p in protected:ck(git('show',B+':'+p).decode('utf-8').replace('\r\n','\n')==text(R/p),'protected owner '+p)
macro=text(R/owners['01']);arc=text(R/'BOOKS/ORANGE/ARCS/ARC_004/ARC.md');evidence=text(R/owners['08'])
ck('<a id="green-arc-current"></a>' in macro and '#green-arc-current)' in arc,'current anchor')
ck('Green closes' in arc and 'Blue is next' in arc,'Green closed Blue next')
for phrase in ['second gala evening','younger son','Mother present','not fixed','No direct Orange noble guilt','No repeated alias','No additional alias']:
 ck(phrase in evidence,'evidence limit '+phrase)
ck('no fear, apology or spoken reprimand' in macro.lower(),'palace character boundary')
links=0
for p,status in files.items():
 target=R/p;ck(target.exists() or target==C/'VALIDATION.json','expectedfile '+p)
 if not target.exists() or target.suffix!='.md' or p.startswith('PROVENANCE/'):continue
 t=text(target)
 if status=='M':
  old=git('show',B+':'+p).decode('utf-8').replace('\r\n','\n')
  added='\n'.join(l[1:] for l in difflib.unified_diff(old.splitlines(),t.splitlines()) if l.startswith('+') and not l.startswith('+++'))
 else:added=t
 if not p.startswith('CHECKPOINTS/'):
  ck(not re.search(r'\b(Kira|Illi|Aina|Daelith|Veilith)\b',added),'protectedspell '+p)
  ck(all(int(d) in [1,2,3,865,905,1800,1801] for d in re.findall(r'\bDay\s*(\d+)',added)),'no new absolute dates '+p)
 for href in re.findall(r'\]\(([^)]+)\)',added):
  if '://' in href or href.startswith('#'):continue
  dest=(target.parent/unquote(href.split('#')[0])).resolve();ck(dest.exists() or dest==C/'VALIDATION.json','link '+p+' -> '+href);links+=1
  if dest.exists():
   parent=R
   for bit in dest.relative_to(R).parts:ck(bit in [x.name for x in parent.iterdir()],'case '+href);parent=parent/bit
actual=set(git('diff','--name-only',B).decode().splitlines());staged=set(git('diff','--cached','--name-only').decode().splitlines())
ck(actual<=set(files) and staged<=set(files),'scoped tracked/staged paths')
ck(not git('diff','--name-only','--diff-filter=D',B).strip(),'no deletions')
ck(not any(p.startswith(('_inbox/','_art/','BOOKS/RED/','WORLD_CLOCK/L1_FANTASY/','WORLD_CLOCK/L2_WORLD_CIVILIZATION/INSTITUTIONS/BLACKSTONE')) for p in actual),'protected paths untouched')
ck(obj(C/'STRUCTURAL_VALIDATION.json')['status']=='PASS','existing structural validation')
ck(subprocess.run([G,'diff','--check',B],cwd=R,capture_output=True).returncode==0,'git diff check')
result=dict(status='PASS' if not errors else 'FAIL',checks=checks,failures=errors,baseline=B,source_members=36,publisher_hashes=35,source_objects_reused=20,unchanged_records=['03','04','05','06'],score_totals=[54,77,80],d06_route_miles=str(length),d06_companion_rows=count,d06_hours=duration,prior_daily_rows=164,links_checked=links,limits='Macro completion, not drafted prose. No absolute dates or Blue outcomes. Existing Yellow dependency and identified evidence/attendance/geometry uncertainties remain OPEN.')
(C/'VALIDATION.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
