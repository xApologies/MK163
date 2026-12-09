"""Validate the scoped Orange Blue author confirmation against its Git baseline.

Working-tree and --staged modes share all semantic and preservation checks.
Only --output writes a receipt; repository/source content is never modified.
Git is used read-only, with optional index-refresh locks disabled.
"""
from pathlib import Path, PurePosixPath
import argparse, csv, difflib, functools, hashlib, html, io, json, os, re, shutil, subprocess
from urllib.parse import unquote, urlsplit

BASELINE='9b15878882bfffdcd4722c89b51c4424bd37ecc5'
CHECKPOINT='CHECKPOINTS/ORANGE_BLUE_AUTHOR_CONFIRMATION_2026_12_09'
PROVENANCE='PROVENANCE/WORKSHOP/ORANGE_BLUE_AUTHOR_CONFIRMATION_2026_12_09'
MACRO='BOOKS/ORANGE/BOOK_MACRO_OUTLINE.md'
ARC='BOOKS/ORANGE/ARCS/ARC_005/ARC.md'
LEDGER='CONTINUITY/BOOK_ORANGE_BLUE_RELATIVE_LEDGER.md'
ENTERPRISE='WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/CHAINMAIL_ROBE_AND_AGE_OF_KNOWLEDGE.md'
ECONOMY='WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/ARMOR_AND_CHAINMAIL_PRICES.md'
NAV=['AGENTS.md','README.md','WORLD_CLOCK/CURRENT_MODEL_INDEX.md']
ACTIVE=[MACRO,ARC,LEDGER,ENTERPRISE,ECONOMY,*NAV]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2])
parser.add_argument('--staged',action='store_true')
parser.add_argument('--output',type=Path)
args=parser.parse_args();ROOT=args.root.resolve()
candidate=Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe'
GIT=str(candidate) if candidate.exists() else shutil.which('git')
if not GIT:raise SystemExit('Git executable is required')
ENV=dict(os.environ,GIT_OPTIONAL_LOCKS='0')
checks=[];details={}
def check(condition,label,**context):
 checks.append({'check':label,'status':'PASS' if condition else 'FAIL',**context})
def git(*parts,root=ROOT):
 return subprocess.run([GIT,'-C',str(root),*parts],check=True,capture_output=True,env=ENV).stdout
def decode(data):return data.decode('utf-8-sig').replace('\r\n','\n')
@functools.lru_cache(None)
def oldbytes(path):return git('show',BASELINE+':'+path)
@functools.lru_cache(None)
def currentbytes(path):return git('show',':'+path) if args.staged else (ROOT/path).read_bytes()
def old(path):return decode(oldbytes(path))
def current(path):return decode(currentbytes(path))
def sha(data):return hashlib.sha256(data).hexdigest()
def plain(text):return re.sub(r'\s+',' ',re.sub(r'[*_`#]','',text)).lower().replace('’',"'")
def section(text,start,end=None):
 value=text.split(start,1)[1]
 return value.split(end,1)[0] if end else value

audit=json.loads(current(CHECKPOINT+'/BASELINE_AUDIT.json'))
expected_doc=json.loads(current(CHECKPOINT+'/EXPECTED_CHANGES.json'))
expected=set(expected_doc['paths'])
check(audit['baseline']==BASELINE,'Pinned baseline matches baseline audit')
check(len(expected)==18,'Exactly eighteen authorized changed paths')
check(len(expected_doc['paths'])==len(expected),'Expected paths are unique')
check(not any(p.startswith(('_art/','_inbox/')) for p in expected),'Unrelated artwork/inbox excluded from expected paths')

# Compare changed paths, rather than reopening the entire historical corpus.
diff_args=['diff','--no-renames','--name-status','-z']+(['--cached'] if args.staged else [])+[BASELINE,'--']
tokens=git(*diff_args).decode('utf-8').split('\0');tracked={};i=0
while i<len(tokens)-1:
 status=tokens[i];path=tokens[i+1];i+=2;tracked[path]=status
check(all(status!='D' for status in tracked.values()),'No tracked deletion',deleted=[p for p,s in tracked.items() if s=='D'])
changed=set(tracked)
if not args.staged:
 untracked={p for p in git('ls-files','--others','--exclude-standard','-z').decode('utf-8').split('\0') if p}
 preserved_untracked={p for p in untracked if p.startswith('_art/')}
 changed.update(untracked-preserved_untracked)
 # On the first run the requested receipt is materialized after validation.
 if args.output and args.output.resolve()==(ROOT/CHECKPOINT/'VALIDATION.json').resolve():changed.add(CHECKPOINT+'/VALIDATION.json')
 details['preserved_untracked_art_files']=len(preserved_untracked)
check(changed==expected,'Exact authorized change set',missing=sorted(expected-changed),unexpected=sorted(changed-expected))
staged_paths={p for p in git('diff','--cached','--name-only','-z','--').decode('utf-8').split('\0') if p}
check(not any(p.startswith(('_art/','_inbox/')) for p in staged_paths),'No unrelated artwork or inbox staged')
check(staged_paths<=expected,'No unrelated staged paths',unexpected=sorted(staged_paths-expected))

protected=[
 'BOOKS/RED','CONTINUITY/RED_RUNNING_DAY_LEDGER.md',
 'CHECKPOINTS/MK163_AERA_LIVE_003','PROVENANCE/WORKSHOP/MK163_AERA_LIVE_003',
 'BOOKS/ORANGE/ARCS/ARC_004',
 'CONTINUITY/BOOK_ORANGE_GREEN_RELATIVE_LEDGER.md','CONTINUITY/BOOK_ORANGE_RUNNING_DAY_LEDGER.md',
 'WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ORANGE_GREEN_RANSOM_EVIDENCE.md',
 'WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ORANGE_GREEN_D06_EXPEDITION.md',
 'WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ORANGE_YELLOW_EXPEDITION_AND_BINDING.md',
 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY',
 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/TECHNOLOGY/ARMOR_MATERIALS_AND_ENHANCEMENT.md',
 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/TECHNOLOGY/ENCHANTING_AINETH.md',
 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/TECHNOLOGY/data/EQUIPMENT_CRYSTAL_RECIPES.csv',
 'WORLD_CLOCK/L1_FANTASY/GENESIS_SYSTEMS_PLANNING.md',
 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/KINGDOM_CITY_CROSSWALK.md']
def isprotected(path):return path!=ECONOMY and any(path==p or path.startswith(p.rstrip('/')+'/') for p in protected)
check(not any(isprotected(p) for p in changed),'Protected historical, Red, Green, calendar, engineering and price paths unchanged')
# Verify preserved Git blob IDs directly; no 36,000-file source-content scan.
baseline_blobs={}
for item in git('ls-tree','-r','-z',BASELINE,'--',*protected).split(b'\0'):
 if not item:continue
 meta,path=item.split(b'\t',1);mode,kind,oid=meta.decode().split();path=path.decode('utf-8')
 if isprotected(path):baseline_blobs[path]=oid
index_blobs={}
for item in git('ls-files','--stage','-z','--',*protected).split(b'\0'):
 if not item:continue
 meta,path=item.split(b'\t',1);mode,oid,stage=meta.decode().split();path=path.decode('utf-8')
 if isprotected(path):
  check(stage=='0','No unresolved index stage: '+path)
  index_blobs[path]=oid
check(index_blobs==baseline_blobs,'All protected indexed Git blobs match baseline',protected_blob_count=len(baseline_blobs))
details['protected_git_blobs']=len(baseline_blobs)

# Price content is byte-for-byte text-equivalent outside the narrow enterprise block.
start='## Enterprise and special-contract preservation';end='Per-piece reference labor'
for label,a,b in [('all armor prices and recipes before enterprise',old(ECONOMY).split(start,1)[0],current(ECONOMY).split(start,1)[0]),('all salary, contract and historical economics after enterprise',old(ECONOMY).split(end,1)[1],current(ECONOMY).split(end,1)[1])]:check(a==b,'Preserved '+label)
for path,marker in [(MACRO,'## Retained preceding record'),(ARC,'## Previous Blue contract'),*[(p,'## Previous record') for p in NAV]]:
 check(old(path).split(marker,1)[1]==current(path).split(marker,1)[1],'Full historical/nonconflicting tail preserved: '+path)
history_marker='# Green 004 character and economic continuity'
check(section(current(ENTERPRISE),history_marker)==section(old(ENTERPRISE),history_marker),'Complete prior Green/Book Red enterprise history retained verbatim')
check(current('.gitattributes').startswith(old('.gitattributes')),'Existing attributes preserved; directive rule appended')
check(PROVENANCE+'/AUTHOR_DIRECTIVE.md -text -whitespace' in current('.gitattributes'),'Author directive exact-byte Git preservation rule')

# Source preservation.
manifest=json.loads(current(PROVENANCE+'/SOURCE_MANIFEST.json'))
check(manifest['baseline']==BASELINE,'Source manifest baseline')
check(manifest.get('narrative_date_assigned') is False,'Manifest assigns no narrative date')
check(len(manifest['files'])==1 and manifest['files'][0]['path']==PROVENANCE+'/AUTHOR_DIRECTIVE.md','One complete direct-author source')
for item in manifest['files']:
 data=currentbytes(item['path']);check(sha(data)==item['sha256'],'Author directive SHA-256 matches manifest');check(len(data)==item['size_bytes'],'Author directive exact byte length')
directive=current(PROVENANCE+'/AUTHOR_DIRECTIVE.md')
check(all(re.search(r'^'+str(n)+r'\. \*\*',directive,re.M) for n in range(1,7)),'All six numbered author decisions retained')

active={MACRO:current(MACRO).split('## Retained preceding record',1)[0],ARC:current(ARC).split('## Previous Blue contract',1)[0],LEDGER:current(LEDGER),ENTERPRISE:current(ENTERPRISE).split('## Retained pre-expansion enterprise history',1)[0],ECONOMY:section(current(ECONOMY),start,end)}
active.update({p:current(p).split('## Previous record',1)[0] for p in NAV})
def confirmed_six(path,text):
 p=plain(text)
 check(bool(re.search(r'37,\s*67,\s*66(?:\s+and\s+|,\s*)35',p)),'Confirmed secondary cluster: '+path)
 check(all(w in p for w in ['kaira','illi','residence','city 52','violet district']),'Confirmed shared City 52 Violet District residence: '+path)
 check(bool(re.search(r'municipal records.{0,55}white nobility.{0,70}six landed noble houses',p)),'Confirmed municipal/White/six-house investigation order: '+path)
 check(bool(re.search(r'60[–-]70%',p)) and 'transductionists' in p and 'city 52' in p,'Confirmed qualified City 52 adoption range: '+path)
 check(bool(re.search(r'four to eight|4\s*→\s*8',p)) and 'city 52' in p,'Confirmed City 52 four-to-eight expansion: '+path)
 check('72' in p and '24' in p and 'accounting month' in p and 'target' in p,'Confirmed 24-worker/72-robe accounting-month target: '+path)
for path in [MACRO,ARC,LEDGER,ENTERPRISE,*NAV]:confirmed_six(path,active[path])
for path,t in active.items():
 p=plain(t)
 check('24' in p and '72' in p and 'target' in p and 'accounting month' in p,'Enterprise totals/units included: '+path)
 check(all(w in p for w in ['actual sales','accepted deliveries','revenue','profit']),'Targets distinguished from financial results: '+path)
 check(bool(re.search(r'20|twenty',p)) and bool(re.search(r'before.{0,70}expansion|pre-expansion',p)),'Historical twenty-worker state chronologically scoped: '+path)
 check(not re.search(r'current staffing remains (?:twenty|20)|not twenty-four|current selected staffing remains|no new hires or expansion event',p),'No stale current twenty-worker claim: '+path)
 for line in t.splitlines():
  low=plain(line)
  if re.search(r'pending|unverified|requiring.{0,30}verification',low) and re.search(r'secondary|residen|municipal|adoption|staffing|workforce|72|60[–-]70|production',low):
   check(bool(re.search(r'formerly|former |previously|no longer|supersed|now.{0,100}confirm|confirm.{0,100}formerly',low)),'Six selections not pending in active context: '+path,excerpt=line[:250])
 for line in t.splitlines():
  if line.startswith('|') and re.search(r'secondary investigation|establish residence|municipal records|approximately 60|kaira expands|each of cities',line,re.I) and path==MACRO:
   check('author-confirmed december 9' in line.lower(),'Recovery-status row promoted to author-confirmed: '+path,excerpt=line[:180])
for path in [MACRO,ENTERPRISE,ECONOMY]:
 found={}
 for line in active[path].splitlines():
  cells=[re.sub(r'[*`]','',c).strip() for c in line.split('|')[1:-1]]
  if len(cells)==3 and re.fullmatch(r'City (?:52|40|21)',cells[0]):found[cells[0]]=tuple(map(int,cells[1:]))
 check(found=={'City 52':(8,24),'City 40':(8,24),'City 21':(8,24)},'Explicit three-city 8/24 table: '+path)
 check(sum(v[0] for v in found.values())==24 and sum(v[1] for v in found.values())==72,'Independent 24/72 arithmetic: '+path)
for path in [ARC,LEDGER,*NAV]:
 p=plain(active[path]);check(bool(re.search(r'52\s*(?:,\s*|/)40\s*(?:and\s+|/)21',p)) and 'each' in p and 'eight' in p and '24 robes per accounting month' in p,'Three-city 8/24 prose agrees with tables: '+path)

# Relative writing frontier, not new dates or outcomes.
ids=re.findall(r'^\| (OB-\d+) \|',current(LEDGER),re.M)
check(ids==re.findall(r'^\| (OB-\d+) \|',old(LEDGER),re.M)==[f'OB-{n:03}' for n in range(1,8)],'Existing seven relative records; no added daily ledger')
for path in [MACRO,ARC,LEDGER]:
 p=plain(active[path]);check('yellow' in p and 'dust' in p and 'discussion' in p,'Crystal/Dust discussion frontier retained: '+path)
 check('council' in p and 'pending' in p,'Unrelated council/foothold verification remains pending: '+path)
 new_dates=set(re.findall(r'\bDay\s+(\d+)\b',current(path)));old_dates=set(re.findall(r'\bDay\s+(\d+)\b',old(path)))
 check(new_dates<=old_dates,'No new absolute narrative day reference: '+path,added=sorted(new_dates-old_dates))

# Verify every active local owner link and every added local Markdown link,
# including explicit HTML IDs and GitHub-style generated heading anchors.
@functools.lru_cache(None)
def anchors(path):
 t=current(path);result=set(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)["\']',t,re.I));seen={}
 for line in t.splitlines():
  match=re.match(r'^#{1,6}\s+(.+?)(?:\s+#+)?$',line)
  if not match:continue
  title=html.unescape(match[1]);title=re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',title)
  slug=re.sub(r'[^\w\- ]','',title.lower()).replace(' ','-');count=seen.get(slug,0);seen[slug]=count+1
  result.add(slug if not count else slug+'-'+str(count))
 return result
link_pairs=set()
for path,t in active.items():
 for href in re.findall(r'\]\(([^)]+)\)',t):link_pairs.add((path,href))
for path in expected:
 if not path.endswith('.md'):continue
 t=current(path)
 try:before=old(path)
 except subprocess.CalledProcessError:before=''
 added='\n'.join(line[1:] for line in difflib.unified_diff(before.splitlines(),t.splitlines(),n=0) if line.startswith('+') and not line.startswith('+++'))
 for href in re.findall(r'\]\(([^)]+)\)',added):link_pairs.add((path,href))
local_links=0
for owner,href in sorted(link_pairs):
 href=href.strip('<>');url=urlsplit(href)
 if url.scheme or href.startswith('//'):continue
 relative=unquote(url.path);target=(ROOT/PurePosixPath(owner).parent/relative).resolve() if relative else ROOT/owner
 check(target.is_relative_to(ROOT),'Local link stays in repository: '+owner+' → '+href)
 if not target.is_relative_to(ROOT):continue
 rel=target.relative_to(ROOT).as_posix()
 try:data=currentbytes(rel);exists=True
 except (FileNotFoundError,subprocess.CalledProcessError):
  exists=bool(not args.staged and args.output and args.output.resolve()==target and rel==CHECKPOINT+'/VALIDATION.json')
 check(exists,'Local link target: '+owner+' → '+href);local_links+=1
 if exists and url.fragment and rel.endswith('.md'):check(unquote(url.fragment) in anchors(rel),'Local anchor: '+owner+' → '+href)
details['local_links_checked']=local_links

# Explicitly verify the two inherited repositories stayed at their captured state.
external={}
for name,record in audit['external_repositories'].items():
 root=Path(record['root']);head=git('rev-parse','HEAD',root=root).decode().strip();status=git('status','--short',root=root).decode().strip()
 check(head==record['head'],name+' HEAD unchanged');check(status==record['status'],name+' working tree unchanged')
 external[name]={'head':head,'status':status,'unchanged':head==record['head'] and status==record['status']}
details['external_repositories']=external
failures=[c for c in checks if c['status']=='FAIL']
receipt={'status':'FAIL' if failures else 'PASS','repository':'xApologies/MK163','baseline':BASELINE,'mode':'staged' if args.staged else 'working_tree','checks_passed':len(checks)-len(failures),'checks_failed':len(failures),'expected_changed_files':len(expected),'confirmed_decisions':6,'cities':{'52':{'blacksmiths':8,'monthly_target':24},'40':{'blacksmiths':8,'monthly_target':24},'21':{'blacksmiths':8,'monthly_target':24}},'totals':{'blacksmiths':24,'monthly_target':72},'production_targets_are_not_financial_results':True,'details':details,'failures':failures,'checks':checks}
if args.output:
 args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in receipt.items() if k!='checks'},ensure_ascii=False,indent=2))
raise SystemExit(1 if failures else 0)
