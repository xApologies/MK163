"""Audit this scoped integration against its immutable baseline and source map.

Run with --root, --aera, --git and --archive. No source or repository mutations;
only the requested JSON report is written. The included package audit is separate.
"""
from pathlib import Path
import argparse, csv, hashlib, io, json, re, subprocess, zipfile
from collections import Counter
from urllib.parse import unquote

ap=argparse.ArgumentParser()
ap.add_argument('--root',type=Path,required=True)
ap.add_argument('--aera',type=Path,required=True)
ap.add_argument('--git',required=True)
ap.add_argument('--archive',type=Path,required=True)
ap.add_argument('--output',type=Path,required=True)
a=ap.parse_args(); R=a.root.resolve(); A=a.aera.resolve()
C=R/'CHECKPOINTS/EQUIPMENT_ECONOMY_2026_12_06'
P=R/'PROVENANCE/WORKSHOP/EQUIPMENT_ECONOMY_2026_12_06'
B='3f627d14775814c1394f691cd2d5f65bc5647425'
checks=[]; failures=[]
def ck(ok,label):
 checks.append(label)
 if not ok:failures.append(label)
def git(*args,root=R):
 return subprocess.check_output([a.git,*args],cwd=root)
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(b):return b.replace(b'\r\n',b'\n')
def rows(p):return list(csv.DictReader(io.StringIO(p.read_text(encoding='utf-8-sig'))))
mapping=json.loads((P/'SOURCE_MAP.json').read_text(encoding='utf-8'))
ck(mapping['baseline']==B,'Correct integration baseline')
ck(sha(a.archive.read_bytes())==mapping['archive_sha256'],'Original ZIP unchanged')
with zipfile.ZipFile(a.archive) as z:
 ck(z.testzip() is None,'ZIP CRC integrity')
 members={i.filename.split('/',1)[1]:z.read(i) for i in z.infolist() if not i.is_dir()}
 ck(set(members)=={r['package_path'] for r in mapping['files']},'Every ZIP member accounted for once')
 ck(len(members)==71,'71 supplied files')
 for r in mapping['files']:
  if r['storage']=='PINNED_GIT_REFERENCE':
   repo=A if r['repository']=='xApologies/AERA' else R
   b=git('show',r['commit']+':'+r['path'],root=repo)
   ck(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==r['git_blob_sha'],'Pinned Git identity: '+r['package_path'])
  else:b=(R/r['path']).read_bytes()
  ck(b==members[r['package_path']],'Lossless source: '+r['package_path'])
  ck(sha(b)==r['sha256'] and len(b)==r['bytes'],'Mapped SHA/size: '+r['package_path'])
 ck(Counter(r['storage'] for r in mapping['files'])=={'NEW_EXACT_BYTES':38,'PINNED_GIT_REFERENCE':32,'EXISTING_EXACT_BYTES':1},'No duplicate repository mirrors or sketch')
O=P/'ORIGINAL'
recipes=rows(R/'WORLD_CLOCK/L2_WORLD_CIVILIZATION/TECHNOLOGY/data/EQUIPMENT_CRYSTAL_RECIPES.csv')
approved=[r for r in rows(O/'data/ENCHANTMENT_RECIPES.csv') if r['status']=='APPROVED']
ck(recipes==approved and len(recipes)==22,'All 22 approved recipe rows exact; proposal excluded')
ck((R/'WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/data/GENESIS_INTERFACE_RANK_PRICES.csv').read_bytes()==(O/'data/CARD_BINDING_PRICES.csv').read_bytes(),'Current interface prices match supplied approved data')
decisions=json.loads((C/'COVERAGE.json').read_text(encoding='utf-8'))
ck([r['id'] for r in decisions]==[f'D-{i:02}' for i in range(1,37)],'All 36 decision IDs covered once')
for d in decisions:
 for p in d['owners']:ck((R/p).is_file(),'Decision owner exists: '+d['id']+' '+p)
op=(C/'OPEN_ITEMS.md').read_text(encoding='utf-8')
ck(re.findall(r'^## (O-\d\d) ',op,re.M)==[f'O-{i:02}' for i in range(1,16)],'All 15 OPEN items retained')
audit=json.loads((C/'INDEPENDENT_AUDIT.json').read_text(encoding='utf-8'))
ck(audit['status']=='PASS' and audit['included_validator']['checks']==1062 and audit['independent_checks']==239,'Included 1062 and independent 239 checks passed')
cat=A/'L1/SHAPINGS/SHAPINGS_MASTER.csv'
ck(sha(cat.read_bytes())=='6c26f926c5caaf3bab8dee82891060d2cf200c6741a9f918ff2480c402b07832','AERA catalogue bytes unchanged')
ck(git('rev-parse','HEAD',root=A).decode().strip()=='870f792d5d90004947acb315db26c091b14ff890','AERA HEAD unchanged')
ck(git('status','--porcelain',root=A)==b'','AERA working tree unchanged')

expected=json.loads((C/'EXPECTED_CHANGES.json').read_text(encoding='utf-8'))
expected_paths=set(expected['paths'])
changed=set(git('diff',B,'--name-only','-z').decode().rstrip('\0').split('\0'))-{''}
untracked=set(git('ls-files','--others','--exclude-standard','-z').decode().rstrip('\0').split('\0'))-{''}
relevant_untracked={p for p in untracked if not p.startswith('_art/')}
ck(changed|relevant_untracked==expected_paths,'Exact intended file scope; unrelated _art excluded')
ck(not any(p.startswith(('_inbox/','_art/','BOOKS/','CONTINUITY/','WORLD_CLOCK/L3_','CONSTITUTIONS/','WORLD_CLOCK/L0_')) or p.lower().endswith('.zip') for p in expected_paths),'No inbox, unrelated narrative/calendar or upstream artifacts')
ck(not git('diff',B,'--diff-filter=D','--name-only'),'No tracked files deleted')
protected=['BOOKS','CONTINUITY','WORLD_CLOCK/L3_CHARACTERS_EVENTS','CONSTITUTIONS','WORLD_CLOCK/L0_NATURAL_LAW']
for prefix in protected:ck(not git('diff',B,'--name-only','--',prefix),'Unchanged protected tree: '+prefix)
old_paths=git('ls-tree','-r','--name-only',B).decode().splitlines()
historical=[p for p in old_paths if p.startswith(('PROVENANCE/','CHECKPOINTS/')) and p!='PROVENANCE/SOURCE_REGISTRY.json']
ck(not (set(historical)&changed) and all((R/p).is_file() for p in historical),'All '+str(len(historical))+' historical source/checkpoint files preserved')
# Keep every prior owner line, allowing only the explicitly quoted old graphic paragraph.
for p in sorted(changed):
 if p.endswith('.md'):
  old=norm(git('show',B+':'+p)).decode('utf-8-sig');new=(R/p).read_text(encoding='utf-8-sig')
  pos=0;ok=True
  for line in old.splitlines():
   if not line:continue
   at=new.find(line,pos)
   if at<0:ok=False;break
   pos=at+len(line)
  ck(ok,'All prior Markdown content retained in order: '+p)
oldreg=json.loads(git('show',B+':PROVENANCE/SOURCE_REGISTRY.json'))
newreg=json.loads((R/'PROVENANCE/SOURCE_REGISTRY.json').read_text(encoding='utf-8'))
for key,value in oldreg.items():
 ck(newreg[key][:len(value)]==value if isinstance(value,list) else newreg[key]==value,'Source registry historical field preserved: '+key)
# Verify newly introduced links; existing unrelated link defects are not this change's scope.
link_re=re.compile(r'(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)')
links=0; prior_broken=[]
for p in sorted(expected_paths):
 if not p.endswith('.md') or '/ORIGINAL/' in p:continue
 q=R/p; text=q.read_text(encoding='utf-8-sig')
 old=git('show',B+':'+p).decode('utf-8-sig') if p in old_paths else ''
 oldlinks=set(link_re.findall(old))
 for raw in link_re.findall(text):
  target=raw.strip().strip('<>')
  if re.match(r'^[A-Za-z][A-Za-z0-9+.-]*:',target) or target.startswith('#'):continue
  target=unquote(target.split('#')[0]);links+=1
  exists=(q.parent/target).exists()
  if not exists and raw in oldlinks:prior_broken.append({'file':p,'target':raw});continue
  ck(exists,'New local link resolves: '+p+' -> '+raw)
check=subprocess.run([a.git,'diff','--check',B],cwd=R,capture_output=True,text=True)
ck(check.returncode==0,'Git whitespace check')
result={'status':'FAIL' if failures else 'PASS','baseline':B,'branch':git('branch','--show-current').decode().strip(),'checks':len(checks),'failures':failures,'source_files':71,'source_storage':dict(Counter(r['storage'] for r in mapping['files'])),'decision_ids':36,'open_items':15,'approved_recipe_rows':22,'local_links_checked':links,'pre_existing_link_issues':prior_broken,'protected_story_calendar_and_history':'unchanged','files_added':len(expected_paths-set(old_paths)),'files_modified':len(expected_paths&set(old_paths)),'files_deleted':0,'checked':checks}
a.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('checked','pre_existing_link_issues')},ensure_ascii=False))
raise SystemExit(bool(failures))
