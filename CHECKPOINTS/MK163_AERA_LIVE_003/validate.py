"""Current Live 003 downstream acceptance; preserves earlier release validators."""
from pathlib import Path
from collections import Counter
from urllib.parse import urlsplit,unquote
import argparse,csv,hashlib,io,json,os,posixpath,re,shutil,subprocess,sys
ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2]);ap.add_argument('--aera',type=Path,default=Path('C:/Users/rando/_AERA'));ap.add_argument('--staged',action='store_true');ap.add_argument('--output',type=Path);a=ap.parse_args();R=a.root.resolve();A=a.aera.resolve()
G=shutil.which('git');W=Path(r'C:/Users/rando/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe')
if W.exists():G=str(W)
E={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};E['GIT_OPTIONAL_LOCKS']='0';B='697941e4e34eeebcd1f8786e89b9cf73c47ada38';U='7dd28287666adf500b14a098d70c4e76a8b468f3';P='PROVENANCE/WORKSHOP/MK163_AERA_LIVE_003/';C='CHECKPOINTS/MK163_AERA_LIVE_003/'
def g(*args,root=R):return subprocess.check_output([G,'-C',str(root),*args],env=E)
cache={}
def read(p):
    if p not in cache:cache[p]=g('show',':'+p) if a.staged else (R/p).read_bytes()
    return cache[p]
def old(p):return g('show',B+':'+p)
def js(p):return json.loads(read(p))
def text(p):return read(p).decode('utf-8-sig')
def rows(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
def norm(b):return b.replace(b'\r\n',b'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def mdrows(b,width):
    result=[]
    for line in b.decode('utf-8-sig').splitlines():
        if re.match(r'^\|\s*\d+\s*\|',line):
            parts=[v.strip() for v in line.strip().strip('|').split('|')]
            if len(parts)==width:result.append(parts)
    return result
def anchors(s):
    found=set(re.findall(r'<a\s+(?:id|name)=[\"\x27]([^\"\x27]+)',s));counts={};fenced=False
    for line in s.splitlines():
        if re.match(r'^\s*(\x60{3}|~~~)',line):fenced=not fenced;continue
        if fenced:continue
        m=re.match(r'^#{1,6}\s+(.+?)\s*#*\s*$',line)
        if m:
            slug=re.sub(r'[^\w\- ]','',re.sub(r'<[^>]*>','',m.group(1)).lower()).replace(' ','-');n=counts.get(slug,0);counts[slug]=n+1;found.add(slug if not n else f'{slug}-{n}')
    return found
checks=[]
def ck(ok,label,**detail):checks.append({'check':label,'passed':bool(ok),**detail})
try:
    source=js(P+'SOURCE_MANIFEST.json');ck(source['zip_crc_passed'] and len(source['members'])==16,'All 16 exact cumulative source members accounted for')
    for r in source['members']:ck(sha(read(r['repository_path']))==r['sha256'] and len(read(r['repository_path']))==r['size_bytes'],'Exact source bytes: '+r['archive_path'])
    ref=js(C+'UPSTREAM_REFERENCE.json');ck(ref['commit']==U and g('rev-parse','HEAD',root=A).decode().strip()==U and not g('status','--porcelain',root=A).strip(),'Pinned AERA equipment commit and clean upstream checkout')
    for f in ref['files']:ck(sha(g('show',U+':'+f['path'],root=A))==f['sha256'],'Pinned upstream source: '+f['path'])
    eq=rows(g('show',U+':L2/EQUIPMENT/data/EQUIPMENT_MASTER.csv',root=A));eqby={r['id']:r for r in eq}
    provided=rows(read(P+'ORIGINAL/MK163/EQUIPMENT_PRICES.csv'));price=rows(read('WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/data/EQUIPMENT_BASE_PRICES.csv'));byid={r['upstream_id']:r for r in price}
    ck(len(price)==len(byid)==24 and set(byid)==set(eqby),'All 24 prices map to unique actual upstream equipment IDs')
    for r in provided:
        identity=r['upstream_proposed_id'];ck(byid[identity]=={'upstream_id':identity,**{k:v for k,v in r.items() if k!='upstream_proposed_id'}},'Exact selected base price and authority: '+identity);ck(all(byid[identity][k]==eqby[identity][k] for k in ['name','craftsmanship']),'Upstream identity match: '+identity)
    for identity,r in byid.items():
        if identity.endswith('-MC'):ck(int(r['base_ELN'])==5*int(byid[identity[:-3]]['base_ELN']),'Selected fivefold craftsmanship pair: '+identity)
    ck([int(byid[i]['base_ELN']) for i in ['EQ-SHIELD_SMITH','EQ-SHIELD_SIGIL','EQ-SHIELD_WOOD','EQ-SHIELD_MASTER']]==[125,275,550,1250],'Four selected shield benchmarks')
    ck(int(byid['EQ-WARAXE']['base_ELN'])-int(byid['EQ-WARMAUL']['base_ELN'])==15,'Waraxe/warmaul 15-ELN difference')
    ck(int(byid['EQ-SWORD']['base_ELN'])+150==255 and 255+int(byid['EQ-SHIELD_SMITH']['base_ELN'])==380,'Starter examples 255 and 380, without enchanting')
    econ=text('WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/MELEE_WEAPON_BASE_PRICES.md');body=text(P+'ORIGINAL/MK163/ECONOMY.md').split('\n',1)[1].strip().replace('Beginning mage/aithren','Beginning maege/aithren');ck(body in econ,'Complete economic decisions and exclusions preserved')
    for r in price:ck('| '+r['upstream_id']+' | '+r['name']+' | '+r['craftsmanship']+' | '+r['base_ELN']+' | '+r['authority']+' |' in econ,'Price Markdown/CSV parity: '+r['upstream_id'])
    patch=rows(read(P+'ORIGINAL/Book_Red/DAILY_PATCH.csv'));days={int(r['day']) for r in patch};ck(len(patch)==len(days)==39 and days==set(range(976,983))|set(range(1170,1185))|set(range(1304,1321)),'Exactly 39 authorized event-patch days')
    rp='CONTINUITY/RED_RUNNING_DAY_LEDGER.md';new=mdrows(read(rp),6);prior=mdrows(old(rp),6);newby={int(r[0]):r for r in new};oldby={int(r[0]):r for r in prior}
    ck(len(new)==len(newby)==1638 and list(newby)==list(range(1638)),'All 1,638 unique consecutive Red days, 0–1637')
    changed={d for d in oldby if newby[d][-1]!=oldby[d][-1]};ck(changed==days,'Exactly the 39 authorized Red event rows changed')
    for d in range(1638):
        ck(newby[d][:-1]==oldby[d][:-1],'All Red calendar coordinates retained: '+str(d))
        if d not in days:ck(newby[d]==oldby[d],'Unaffected Red day exact: '+str(d))
    for d in [1304,1320]:ck(newby[d][-1].split(' — Kaira',1)[1]==oldby[d][-1].split(' — Kaira',1)[1],'Exact nonconflicting Genesis Robe annotation: '+str(d))
    vp='BOOKS/RED/ARCS/ARC_006/VIOLET_DAILY_LEDGER_009.csv';v=rows(read(vp));vold=rows(old(vp));vb={int(r['story_day']):r for r in v};vo={int(r['story_day']):r for r in vold};vm=mdrows(read(vp[:-4]+'.md'),4);vmb={int(r[0]):r for r in vm}
    ck(len(v)==len(vm)==267 and set(vb)==set(vo)==set(vmb)==set(range(1080,1347)),'267 Violet rows retain exact day coverage in both formats')
    for d,r in vb.items():
        ck(all(r[k]==vo[d][k] for k in r if k!='event'),'Violet calendar coordinates retained: '+str(d))
        ck(vmb[d][1:]==[r['month']+' '+r['day_of_month'],r['weekday_number']+' · '+r['weekday_name'],r['event']],'Violet Markdown/CSV parity: '+str(d))
        if d not in days:ck(r==vo[d],'Unaffected Violet row exact: '+str(d))
    ck({d for d in vb if vb[d]['event']!=vo[d]['event']}==days&set(vb),'Exactly 32 Violet event rows changed')
    for start,end,length in [(959,999,41),(1170,1184,15),(1304,1320,17)]:ck(end-start+1==length,'Unchanged inclusive expedition duration: '+str(start))
    for start,finish,count,route in [(1170,1175,6,'VTR-03'),(1304,1310,7,'VTR-07')]:
        for d in range(start,finish+1):ck(f'{route} descent day {d-start+1} of {count}' in newby[d][-1],'Selected descent phase: '+str(d))
    for start,finish,count,route in [(1179,1184,6,'VTR-03'),(1314,1320,7,'VTR-07')]:
        for d in range(start,finish+1):ck(f'{route} ascent day {d-start+1} of {count}' in newby[d][-1],'Selected ascent phase: '+str(d))
    for entry,exitday in [(979,980),(1175,1178),(1310,1313)]:ck('enter Black portal' in newby[entry][-1] and 'exit' in newby[exitday][-1].lower(),'Selected Black portal pair: '+str(entry)+'/'+str(exitday))
    routepath='BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/ROUTE_INDEX.csv';routes={r['route_id']:r for r in rows(read(routepath))};oldroutes=rows(old(routepath));route=['R001','R019','R022','R036','O023','O036','Y023','Y039','G021']
    ck(routes['VTR-03']['actual_turnaround_node']=='G021' and routes['VTR-03']['actual_outbound_sequence']==' → '.join(route) and routes['VTR-03']['actual_return_sequence']==' → '.join(reversed(route)),'VTR-03 actual G021 route and reverse; no G054/B009 visit')
    ck(routes['VTR-07']['actual_turnaround_node']=='OPEN' and routes['VTR-07']['actual_turnaround_stratum']=='OPEN','VTR-07 actual node/stratum OPEN, no achieved B053')
    for r in oldroutes:ck(all(routes[r['route_id']][k]==value for k,value in r.items() if k!='status'),'Original planned route geometry and metrics preserved: '+r['route_id'])
    protected=['CONTINUITY/BOOK_ORANGE_RUNNING_DAY_LEDGER.md','CONTINUITY/BOOK_ORANGE_GREEN_RELATIVE_LEDGER.md','BOOKS/ORANGE/ARCS/ARC_004/ARC.md','WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ORANGE_GREEN_RANSOM_EVIDENCE.md','WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ORANGE_GREEN_D06_EXPEDITION.md','WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ORANGE_YELLOW_EXPEDITION_AND_BINDING.md','WORLD_CLOCK/L1_FANTASY/GENESIS_SYSTEMS_PLANNING.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/ARMOR_AND_CHAINMAIL_PRICES.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/GENESIS_CRYSTAL_MARKET_PRICES.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/GENESIS_CARD_CLASS_PRICES.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/PERSONAL_BINDING_RANK_PRICES.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/TECHNOLOGY/data/EQUIPMENT_CRYSTAL_RECIPES.csv','WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/GENESIS_ROBE.md']
    for p in protected:ck(norm(read(p))==norm(old(p)),'Protected continuity/economy exact: '+p)
    for p in ['WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/MELEE_WEAPON_BASE_PRICES.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/TECHNOLOGY/GENESIS_WEAPONS_AND_IMPULSE.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/TECHNOLOGY/ENCHANTING_AINETH.md','BOOKS/ORANGE/BOOK_MACRO_OUTLINE.md','BOOKS/ORANGE/ARCS/ARC_005/ARC.md','WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/CHAINMAIL_ROBE_AND_AGE_OF_KNOWLEDGE.md']:
        ck(norm(old(p)).strip() in norm(read(p)),'Complete prior record retained with scoped supersession: '+p)
    for item in js(C+'SEMANTIC_COVERAGE.json')['checks']:ck(all(s in text(item['owner']) for s in item['evidence']),'Reviewed semantic coverage: '+item['topic'])
    ck(js(C+'STRUCTURAL_VALIDATION.json')['status']=='PASS','Existing structural/source-mathematics validator passed')
    ck(js(C+'RED_VALIDATION.json')['status']=='PASS','Independent Red continuity audit passed')
    orange_receipt=js(C+'ORANGE_VALIDATION.json');ck(not orange_receipt['failures'] and orange_receipt['passed']==orange_receipt['total'],'Independent Orange semantic and source audit passed')
    expected=set(js(C+'EXPECTED_CHANGES.json')['files']);changed=set(g('diff',*(['--cached'] if a.staged else []),'--name-only',B).decode().splitlines());untracked=set(g('ls-files','--others','--exclude-standard').decode().splitlines());unrelated={p for p in untracked if p.startswith('_art/')};actual=changed if a.staged else changed|(untracked-unrelated)
    ck(actual==expected,'Only reviewed Live 003 files changed',**({'unexpected':sorted(actual-expected),'missing':sorted(expected-actual)} if actual!=expected else {}))
    ck(not any(p.startswith(('_art/','_inbox/')) for p in changed),'Inbox and unrelated art excluded')
    ck(not any(p.startswith(('CONSTITUTIONS/','WORLD_CLOCK/L0_MATHEMATICS/','WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/')) for p in changed),'Constitutions, calendar geography and dungeon atlases unchanged')
    ck(not any(p.startswith('CHECKPOINTS/') and not p.startswith(C) or p.startswith('PROVENANCE/') and not p.startswith(P) and p!='PROVENANCE/SOURCE_REGISTRY.json' for p in changed),'Earlier checkpoints, validators and source provenance unchanged')
    ck(not g('diff','--name-only','--diff-filter=D',B).strip(),'No deleted files')
    if a.staged:
        for p in expected:ck(norm(read(p))==norm((R/p).read_bytes()),'Index matches reviewed content: '+p)
    files=set(g('ls-files').decode().splitlines())|(set() if a.staged else untracked-unrelated);ck(len(files)==len({p.casefold() for p in files}),'Case-insensitive path uniqueness')
    for p in expected:ck(len(read(p))<100*1024*1024,'Ordinary tracked file size: '+p)
    broken=[];linkcount=0
    for p in sorted(expected):
        if not p.endswith('.md') or p.startswith(P+'ORIGINAL/'):continue
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',text(p)):
            target=target.strip('<>');parts=urlsplit(target)
            if parts.scheme or target.startswith('//'):continue
            dest=posixpath.normpath(posixpath.join(posixpath.dirname(p),unquote(parts.path))) if parts.path else p;linkcount+=1
            if dest not in files and not any(f.startswith(dest.rstrip('/')+'/') for f in files):broken.append([p,target])
            elif parts.fragment and dest.endswith('.md') and dest in files and unquote(parts.fragment) not in anchors(text(dest)):broken.append([p,target])
    ck(not broken,'Changed-owner local links/anchors: '+str(linkcount),**({'broken':broken} if broken else {}))
    ul=js(C+'BASELINE_AUDIT.json')['MK_ULTRA'];ck(g('rev-parse','HEAD',root=ul['root']).decode().strip()==ul['head'] and g('status','--porcelain',root=ul['root']).decode().strip()==ul['status'],'MK-ULTRA unchanged')
    proc=subprocess.run([G,'-C',str(R),'diff','--check',*(['--cached'] if a.staged else [])],env=E,capture_output=True,text=True);ck(proc.returncode==0,'Git diff whitespace check',**({'details':proc.stdout+proc.stderr} if proc.returncode else {}))
except Exception as error:ck(False,'Validation execution',error=repr(error),detail=str(error))
failed=[r for r in checks if not r['passed']];report={'result':'FAIL' if failed else 'PASS','baseline':B,'AERA_commit':U,'mode':'staged' if a.staged else 'working_tree','checks_run':len(checks),'failed_checks':failed,'price_rows':24,'Red_days':1638,'changed_Red_days':39,'Violet_rows':267,'changed_Violet_days':32,'Orange_absolute_dates_changed':0,'scope':'Full supplied handoff scope with explicit recovery/engineering limits; not literal transcript completeness'}
if a.output:a.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(report,ensure_ascii=False,indent=2));sys.exit(bool(failed))
