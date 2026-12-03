"""Reproducible mechanical audit of the scoped Orange 013 integration."""
import csv
import hashlib
import io
import json
import re
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[2]
C = Path(__file__).resolve().parent
G = 'C:/Users/rando/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe'
def git(*args):
    return subprocess.check_output([G, *args], cwd=R)
def text(p):
    return p.read_text(encoding='utf-8-sig')
def obj(p):
    return json.loads(text(p))
checks, failures = 0, []
def check(ok, label):
    global checks
    checks += 1
    if not ok:
        failures.append(label)
expect = obj(C / 'EXPECTED_CHANGES.json')
B, files = expect['baseline'], expect['files']
source = R / 'PROVENANCE/WORKSHOP/ORANGE_LIVE_013'
mapping = obj(source / 'SOURCE_MAP.json')
manifest = obj(source / 'DELIVERY/MANIFEST.json')['sha256']
check(len(manifest) == 9 and len(mapping['files']) == 10, 'source counts')
for item in mapping['files']:
    data = (R / item['target']).read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    check(digest == item['sha256'] and len(data) == item['bytes'], 'source preserved: ' + item['target'])
    if item['member'] in manifest:
        check(digest == manifest[item['member']], 'publisher hash: ' + item['member'])
    # If staged, verify Git will retain the exact original bytes.
    tracked = subprocess.run([G, 'show', ':' + item['target']], cwd=R, capture_output=True)
    if tracked.returncode == 0:
        check(tracked.stdout == data, 'staged source bytes: ' + item['target'])
for p, blob in obj(C / 'SOURCE_BASELINE.json')['observed_blobs'].items():
    check(git('rev-parse', B + ':' + p).decode().strip() == blob, 'publisher baseline: ' + p)

months = [('Aelor',33),('Aerith',32),('Aelora',31),('Aevrin',33),('Aelis',31),('Aevor',32),('Aelith',33),('Aerion',32),('Aeveth',31),('Aesith',33),('Aeleth',32)]
week = ['Ailar','Aiden','Aiveth','Ailor','Aithen','Aiven']
def calendar(d):
    ordinal = (d + 69) % 353 + 1
    day = ordinal
    for num, (month, length) in enumerate(months, 1):
        if day <= length:
            break
        day -= length
    wn = (d + 4) % 6 + 1
    return dict(relative_calendar_year_index=(d+69)//353+1, year_ordinal=ordinal, month_number=num, month=month, day_of_month=day, days_in_month=length, weekday_number=wn, weekday=week[wn-1])
check(sum(n for _,n in months) == 353, 'month lengths sum to 353')
calowner = 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/ASTRONOMY/STARSCAPE_AND_CALENDAR.md'
oldcal = git('show', B + ':' + calowner).decode('utf-8')
check(text(R/calowner) == oldcal.replace('\r\n','\n'), 'calendar owner unchanged')
check('31-hour' in oldcal, '31-hour day retained')
csv_counts = {}
for name, start in [('CALENDAR_FULL_THROUGH_1800.csv',0),('BOOK_ORANGE_CALENDAR_AND_DELTA.csv',1638)]:
    rows = list(csv.DictReader(io.StringIO(text(C/name))))
    csv_counts[name] = len(rows)
    check([int(row['running_day']) for row in rows] == list(range(start,1801)), name + ' unique consecutive rows')
    for row in rows:
        d = int(row['running_day'])
        for k,v in calendar(d).items():
            check(row[k] == str(v), name + ' day ' + str(d) + ' field ' + k)

def ledger(t):
    return [(int(m.group(1)), m.group(0)) for m in re.finditer(r'^\| (\d+) \|[^\n]*',t,re.M)]
lp = 'CONTINUITY/BOOK_ORANGE_RUNNING_DAY_LEDGER.md'
before = git('show',B+':'+lp).decode('utf-8').replace('\r\n','\n')
after = text(R/lp)
oldrows, rows = ledger(before), ledger(after)
check(len(oldrows)==139 and rows[:139] == oldrows, 'all prior 139 ledger rows unchanged')
check([d for d,_ in rows] == list(range(1637,1801)), '164 unique consecutive ledger rows')
check(rows[139:] == ledger(text(C/'DAILY_LEDGER_APPEND.md')), 'exact 25 narrative rows appended')
check(after.index('| 1800 |') < after.index('## Green Realm scene sequence'), 'append before non-ledger sections')
for d,line in rows:
    parts = [x.strip() for x in line.split('|')]
    cal = calendar(d)
    check(parts[2] == f"{cal['month']} {cal['day_of_month']}", 'ledger date '+str(d))
    check(parts[3] == f"{cal['weekday']} — Day {cal['weekday_number']}", 'ledger weekday '+str(d))
for d,m,day,wd,wn in [(1775,'Aelora',15,'Ailor',4),(1798,'Aevrin',7,'Aiveth',3),(1799,'Aevrin',8,'Ailor',4),(1800,'Aevrin',9,'Aithen',5),(1801,'Aevrin',10,'Aiven',6)]:
    c=calendar(d)
    check((c['month'],c['day_of_month'],c['weekday'],c['weekday_number'])==(m,day,wd,wn), 'required anchor '+str(d))
check(1798-1775==23 and 1800-1775==25 and 1800-1638+1==163, 'elapsed and inclusive arithmetic')

eventp = 'WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ORANGE_YELLOW_EXPEDITION_AND_BINDING.md'
event = text(R/eventp)
check(text(C/'AUTHOR_DECISIONS.md') in event, 'full author decisions retained in event')
for phrase in ['MK163-ORANGE-YELLOW-013','still unbonded','overnight','midday','formal second Black Binding','explicitly OPEN dependency','independent consent','Y-TAC','exact achievement event','Amplification System introduction remains OPEN']:
    check(phrase in event, 'event boundary: '+phrase)
for p in ['BOOKS/ORANGE/ARCS/ARC_003/ARC.md','BOOKS/ORANGE/BOOK_MACRO_OUTLINE.md','WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/SIX_BLACK_BONDS.md','WORLD_CLOCK/L2_WORLD_CIVILIZATION/REALMS/ORANGE_VAELITH.md']:
    t=text(R/p)
    check('1800' in t and 'OPEN' in t and 'restoration' in t, 'scoped restoration conflict: '+p)
check('No opening scene or investigation action is assigned to this day' in text(R/'BOOKS/ORANGE/ARCS/ARC_004/ARC.md'), 'Green anchor without event')

special = {lp,'BOOKS/ORANGE/ARCS/ARC_003/ARC.md','BOOKS/ORANGE/ARCS/ARC_004/ARC.md','PROVENANCE/SOURCE_REGISTRY.json'}
alllinks=0
for p,status in files.items():
    target=R/p
    check(target.exists() or p.endswith('/VALIDATION.json'), 'expected path '+p)
    if not target.exists():
        continue
    old=''
    if status=='M':
        old=git('show',B+':'+p).decode('utf-8-sig').replace('\r\n','\n')
        if p not in special:
            check(old.strip() in text(target), 'prior full record retained: '+p)
    if target.suffix=='.md' and not any(p==f['target'] for f in mapping['files']):
        new=text(target)
        if old and old.strip() in new:
            new=new.replace(old.strip(),'')
        check(not re.search(r'\b(Kira|Nix|Illi|Aina|Daelith|Veilith|Vaylith)\b',new), 'protected spelling in additions: '+p)
        for href in re.findall(r'\]\(([^)]+)\)',new):
            if '://' in href or href.startswith('#'):
                continue
            link=(target.parent/href.split('#')[0]).resolve()
            exists=link.exists() or link==C/'VALIDATION.json'
            check(exists,'relative link: '+p+' -> '+href)
            if link.exists():
                relative=link.relative_to(R)
                parent=R
                for piece in relative.parts:
                    check(piece in [x.name for x in parent.iterdir()], 'case-sensitive link segment: '+href)
                    parent=parent/piece
            alllinks+=1

prior=json.loads(git('show',B+':PROVENANCE/SOURCE_REGISTRY.json'))
current=obj(R/'PROVENANCE/SOURCE_REGISTRY.json')
added=current['subsequent_deliveries'].pop()
check(current==prior and added['id']=='MK163_ORANGE_LIVE_013','source registry additive only')
actual=set(git('diff','--name-only',B).decode().splitlines())
check(actual <= set(files), 'tracked changed paths within approved scope')
check(not git('diff','--name-only','--diff-filter=D',B).strip(), 'no deleted files')
staged=set(git('diff','--cached','--name-only').decode().splitlines())
check(staged <= set(files), 'staged paths exclude unrelated files')
check(not any(p.startswith(('_inbox/','_art/','BOOKS/RED/','WORLD_CLOCK/L1_FANTASY/')) for p in actual), 'inbox/artwork/Red/Genesis allocations excluded')
check(obj(C/'STRUCTURAL_VALIDATION.json')['status']=='PASS', 'existing structural validator passes')
check(subprocess.run([G,'diff','--check',B],cwd=R,capture_output=True).returncode==0, 'git diff --check')
report=dict(status='PASS' if not failures else 'FAIL',baseline=B,checks=checks,failures=failures,manifest_hashes=9,original_source_files=10,source_baseline_blobs=4,calendar_csv_rows=csv_counts,ledger_rows=len(rows),preserved_prior_rows=len(oldrows),appended_rows=25,relative_links_checked=alllinks,open_items=['013-RESTORATION: author-directed unresolved restoration/Binding dependency','Unselected realm-local chronology, hours, facility/procedure and inherited source limitations'],limits='Calendar and mechanical/source integrity; no invented realm-local timing, complete transcript claim or restoration mechanism.')
(C/'VALIDATION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(bool(failures))
