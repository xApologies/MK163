"""Current Live 003 Book Red gate against the pre-integration Git baseline.

Run normally for the working tree or with --staged for the Git index.
Historical 009/010 validators are preserved; this gate validates their explicit
Live 003 supersessions. No repository mutation occurs. Optional --json writes a
validation receipt to the supplied path.
"""
from pathlib import Path
import argparse, csv, io, json, re, subprocess, shutil, functools

parser=argparse.ArgumentParser()
parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2])
parser.add_argument('--staged',action='store_true')
parser.add_argument('--baseline',default='697941e4e34eeebcd1f8786e89b9cf73c47ada38')
parser.add_argument('--json',type=Path)
args=parser.parse_args()
ROOT=args.root.resolve()
candidate=Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe'
GIT=str(candidate) if candidate.exists() else shutil.which('git')
if not GIT:raise SystemExit('Git executable is required')
SOURCE='PROVENANCE/WORKSHOP/MK163_AERA_LIVE_003/ORIGINAL'
LEDGER='CONTINUITY/RED_RUNNING_DAY_LEDGER.md'
ARC='BOOKS/RED/ARCS/ARC_006'
ROUTES=ARC+'/TRAINING_ROUTES_005'
EVENT='WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/KAIRA_BLUE_MINERAL_VAEN_EXPEDITION.md'
checks=[]
def check(ok,label):
 if not ok:raise AssertionError(label)
 checks.append(label)
def git(*a):return subprocess.run([GIT,'-C',str(ROOT),*a],check=True,capture_output=True).stdout
@functools.lru_cache(None)
def oldbytes(p):return git('show',args.baseline+':'+p)
@functools.lru_cache(None)
def currentbytes(p):return git('show',':'+p) if args.staged else (ROOT/p).read_bytes()
def decode(b):return b.decode('utf-8-sig').replace('\r\n','\n')
def baseline_text(p):return decode(oldbytes(p))
def current(p):return decode(currentbytes(p))
def rows(t):return list(csv.DictReader(io.StringIO(t,newline='')))
def mdrows(t,n):
 return {int(c[0]):c for line in t.splitlines() if re.match(r'^\| \d+ \|',line) and len(c:=[x.strip() for x in line.split('|')[1:-1]])==n}

paths=['BOOKS/RED/ARCS/ARC_006/VIOLET_DAILY_LEDGER_009.csv', 'BOOKS/RED/ARCS/ARC_006/VIOLET_DAILY_LEDGER_009.md', 'CONTINUITY/RED_RUNNING_DAY_LEDGER.md', 'WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/KAIRA_BLUE_MINERAL_VAEN_EXPEDITION.md', 'BOOKS/RED/ARCS/ARC_005/ARC.md', 'BOOKS/RED/ARCS/ARC_006/ARC.md', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/VTR-03.md', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/VTR-07.md', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/ROUTE_INDEX.csv', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/README.md', 'BOOKS/RED/BOOK_OVERVIEW.md', 'CONTINUITY/SERIES_STATE_AND_EVENT_LEDGER.md']
frozen=['BOOKS/RED/ARCS/ARC_001/ARC.md', 'BOOKS/RED/ARCS/ARC_001/STONE_HOLLOW_AWAKENING_DETAIL.md', 'BOOKS/RED/ARCS/ARC_001/WORKSHOP_RECONCILIATION_DELTA.md', 'BOOKS/RED/ARCS/ARC_002/ARC.md', 'BOOKS/RED/ARCS/ARC_002/SCENE_DEVELOPMENT_BOUNDARIES_AND_CITY_ROUTINES.md', 'BOOKS/RED/ARCS/ARC_002/WORKSHOP_EXPANSION_DELTA.md', 'BOOKS/RED/ARCS/ARC_003/ARC.md', 'BOOKS/RED/ARCS/ARC_004/ARC.md', 'BOOKS/RED/ARCS/ARC_006/DUNGEON_ATLAS_002_BRIDGE.md', 'BOOKS/RED/ARCS/ARC_006/FIRST_VAELUM_TRIAL_R001_B041.md', 'BOOKS/RED/ARCS/ARC_006/FIRST_VAELUM_TRIAL_R001_B041_NODES.csv', 'BOOKS/RED/ARCS/ARC_006/VIOLET_CSR_TRAVERSAL_HANDOFF.md', 'BOOKS/RED/ARCS/ARC_006/VIOLET_DAILY_LEDGER_008.md', 'BOOKS/RED/ARCS/ARC_007/ARC.md', 'BOOKS/RED/ARCS/ARC_007/RACE_CHRONOMETERS_AND_STANDINGS.md', 'BOOKS/RED/ARCS/ARC_007/TOURNAMENT_RACES.md', 'BOOKS/RED/ARCS/ARC_007/WHITE_DAILY_LEDGER.csv', 'BOOKS/RED/ARCS/ARC_007/WHITE_DAILY_LEDGER.md', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/ROUTE_NODE_EXPECTATIONS.csv', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/ROUTE_PASSAGES.csv', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/VTR-01.md', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/VTR-02.md', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/VTR-04.md', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/VTR-05.md', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/VTR-06.md', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/VTR-08.md', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/VTR-09.md', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/VTR-10.md', 'BOOKS/RED/ARCS/ARC_006/TRAINING_ROUTES_005/VTR-11.md', 'BOOKS/RED/ARCS/ARC_007/ROUTES/b02_stage_two.md', 'BOOKS/RED/ARCS/ARC_007/ROUTES/b03_qualifier.md', 'BOOKS/RED/ARCS/ARC_007/ROUTES/blue_domain_v1.md', 'BOOKS/RED/ARCS/ARC_007/ROUTES/blue_domain_v2.md', 'BOOKS/RED/ARCS/ARC_007/ROUTES/green_domain_v1.md', 'BOOKS/RED/ARCS/ARC_007/ROUTES/green_domain_v2.md', 'BOOKS/RED/ARCS/ARC_007/ROUTES/README.md', 'BOOKS/RED/ARCS/ARC_007/ROUTES/violet_domain_v1.md', 'BOOKS/RED/ARCS/ARC_007/ROUTES/violet_domain_v2_royal_final.md', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/AUTHOR_DECISIONS_AND_SCOPE.md', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/BLUE_CAPITAL_DUNGEON_ATLAS_002.pdf', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/DATA_DICTIONARY.md', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/DUNGEON_EXPLORER.html', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/ENVIRONMENT_COMPANION_003.md', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/README.md', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/adjacency.csv', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/dungeon_graph.graphml', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/dungeon_graph.json', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/edges.csv', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/environment_nodes_003.csv', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/environment_passages_003.csv', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/environment_regions_003.csv', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/environment_summary_003.json', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/environment_waterways_003.csv', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/nodes.csv', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/stratum_connections.csv', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/VALIDATION.json', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/view_index.csv', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/01_MASTER_DEPTH_NETWORK.pdf', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/01_MASTER_DEPTH_NETWORK.png', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/01_MASTER_DEPTH_NETWORK.svg', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/02_SECOND_DEPTH_NETWORK.pdf', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/02_SECOND_DEPTH_NETWORK.png', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/02_SECOND_DEPTH_NETWORK.svg', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/03_RED_PLAN.pdf', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/03_RED_PLAN.png', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/03_RED_PLAN.svg', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/04_ORANGE_PLAN.pdf', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/04_ORANGE_PLAN.png', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/04_ORANGE_PLAN.svg', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/05_YELLOW_PLAN.pdf', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/05_YELLOW_PLAN.png', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/05_YELLOW_PLAN.svg', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/06_GREEN_PLAN.pdf', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/06_GREEN_PLAN.png', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/06_GREEN_PLAN.svg', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/07_BLUE_PLAN.pdf', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/07_BLUE_PLAN.png', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/07_BLUE_PLAN.svg', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/08_COMMON_SCALE_OVERLAY.pdf', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/08_COMMON_SCALE_OVERLAY.png', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/08_COMMON_SCALE_OVERLAY.svg', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/ENVIRONMENT_003_BLUE.png', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/ENVIRONMENT_003_GREEN.png', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/ENVIRONMENT_003_ORANGE.png', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/ENVIRONMENT_003_RED.png', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/maps/ENVIRONMENT_003_YELLOW.png', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/tools/build_viewer.py', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/tools/generate_proposal_002.py', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/tools/render_atlas.py', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/tools/requirements.txt', 'WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/tools/validate_graph.py', 'CHECKPOINTS/VIOLET_CUMULATIVE_009/INTEGRATION_REPORT.md', 'CHECKPOINTS/VIOLET_CUMULATIVE_009/ROUTE_VALIDATION.json', 'CHECKPOINTS/VIOLET_CUMULATIVE_009/validate_checkpoint.py', 'CHECKPOINTS/VIOLET_CUMULATIVE_009/VALIDATION.json', 'CHECKPOINTS/VIOLET_CUMULATIVE_010/APPLIED_OVERLAY.json', 'CHECKPOINTS/VIOLET_CUMULATIVE_010/INTEGRATION_REPORT.md', 'CHECKPOINTS/VIOLET_CUMULATIVE_010/validate_checkpoint.py', 'CHECKPOINTS/VIOLET_CUMULATIVE_010/VALIDATION.json', 'WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/GENESIS_ROBE.md']
for rel in frozen:
 a=oldbytes(rel);b=currentbytes(rel)
 if Path(rel).suffix.lower() in {'.md','.csv','.json','.py','.txt','.svg'}:
  same=decode(a)==decode(b)
 else:same=a==b
 check(same,'Preserved baseline file: '+rel)
patch=rows(current(SOURCE+'/Book_Red/DAILY_PATCH.csv'))
byday={int(r['day']):r for r in patch};changed=set(byday)
check(len(patch)==39 and len(changed)==39,'39 unique author patch rows')
check(changed==set(range(976,983))|set(range(1170,1185))|set(range(1304,1321)),'Exact three patch intervals')
before=mdrows(baseline_text(LEDGER),6);after=mdrows(current(LEDGER),6)
check(list(before)==list(after)==list(range(1638)),'All 1,638 unique consecutive Red days')
check({d for d in before if before[d]!=after[d]}==changed,'Exactly 39 Red rows changed')
for d in before:
 check(before[d][:-1]==after[d][:-1],f'Unchanged Red calendar coordinates {d}')
 if d not in changed:check(before[d]==after[d],f'Unchanged full Red row {d}')
for d,source in byday.items():
 e=after[d][-1].split(' [Violet plan]',1)[0]
 e=re.sub(r'^VTR-0[37] ','',e)
 e=re.sub(r' of [67](?=;| from|$)','',e)
 check(e.lower().startswith(source['revised_phase_event'].lower()),f'Author event preserved {d}')
calendar=[('Aelor',33),('Aerith',32),('Aelora',31),('Aevrin',33),('Aelis',31),('Aevor',32),('Aelith',33),('Aerion',32),('Aeveth',31),('Aesith',33),('Aeleth',32)]
week=['Ailar','Aiden','Aiveth','Ailor','Aithen','Aiven']
for d,r in after.items():
 rem=(d+69)%353
 for name,n in calendar:
  if rem<n:
   check([r[1],r[2],r[4]]==[name,str(rem+1),week[(d+4)%6]],f'Recomputed calendar {d}');break
  rem-=n

violet_before=rows(baseline_text(ARC+'/VIOLET_DAILY_LEDGER_009.csv'))
violet_after=rows(current(ARC+'/VIOLET_DAILY_LEDGER_009.csv'))
violet_md=mdrows(current(ARC+'/VIOLET_DAILY_LEDGER_009.md'),4)
violet_changed=changed-set(range(976,983))
check([int(r['story_day']) for r in violet_after]==list(range(1080,1347)),'All 267 consecutive Violet records')
check({int(a['story_day']) for a,b in zip(violet_before,violet_after) if a!=b}==violet_changed,'Exactly 32 Violet rows changed')
for old,new in zip(violet_before,violet_after):
 d=int(new['story_day'])
 check({k:v for k,v in old.items() if k!='event'}=={k:v for k,v in new.items() if k!='event'},f'Unchanged Violet coordinates {d}')
 check(violet_md[d]==[new['story_day'],new['month']+' '+new['day_of_month'],new['weekday_number']+' · '+new['weekday_name'],new['event']],f'Violet Markdown/CSV parity {d}')
 if d in violet_changed:
  check(new['event'].split(' — ',1)[0]==after[d][-1].split(' [Violet plan]',1)[0],f'Red/Violet event parity {d}')
 if d in {1304,1320}:
  check(new['event'].split(' — ',1)[1]==old['event'].split(' — ',1)[1],f'Exact Violet robe annotation {d}')
  check(after[d][-1].split(' — ',1)[1]==before[d][-1].split(' — ',1)[1],f'Exact Red robe annotation {d}')

oldindex=rows(baseline_text(ROUTES+'/ROUTE_INDEX.csv'));newindex=rows(current(ROUTES+'/ROUTE_INDEX.csv'))
check(len(oldindex)==len(newindex)==11,'Eleven original route records retained')
check(len(newindex[0])==len(oldindex[0])+16,'Sixteen scoped current-occurrence fields appended')
for a,b in zip(oldindex,newindex):
 for key,val in a.items():
  if key=='status' and a['route_id'] in {'VTR-03','VTR-07'}:continue
  check(b[key]==val,'Original planned route field preserved: '+a['route_id']+'/'+key)
idx={r['route_id']:r for r in newindex}
actual=['R001','R019','R022','R036','O023','O036','Y023','Y039','G021']
check(idx['VTR-03']['actual_outbound_sequence']==' → '.join(actual),'Exact VTR-03 selected outbound')
check(idx['VTR-03']['actual_return_sequence']==' → '.join(actual[::-1]),'Exact reversed VTR-03 selected return')
check(idx['VTR-03']['actual_turnaround_node']=='G021','VTR-03 turns at G021')
check(all(idx['VTR-07'][k]=='OPEN' for k in ['actual_turnaround_node','actual_turnaround_stratum','actual_outbound_sequence','actual_return_sequence']),'VTR-07 unknown node, stratum and actual sequences')
for rid,vals in [('VTR-03',[1170,1175,1175,1178,1179,1184]),('VTR-07',[1304,1310,1310,1313,1314,1320])]:
 for key,val in zip(['descent_start','descent_end','black_entry_day','black_exit_day','ascent_start','ascent_end'],vals):check(idx[rid][key]==str(val),rid+' phase '+key)
 check(idx[rid]['training_objective_status']=='ABANDONED',rid+' training objective abandoned')
edges=rows(current('WORLD_CLOCK/L2_WORLD_CIVILIZATION/GEOGRAPHY/BLUE_CAPITAL_DUNGEON_ATLAS/data/edges.csv'))
edgepairs={frozenset([r['source'],r['target']]) for r in edges}
for n1,n2 in zip(actual,actual[1:]):check(frozenset([n1,n2]) in edgepairs,'Existing atlas passage '+n1+'–'+n2)
check('G054' not in actual and 'B009' not in actual,'Excluded downstream nodes absent from actual route')
for start,end,length in [(959,999,41),(1170,1184,15),(1304,1320,17),(1179,1184,6),(1314,1320,7)]:check(end-start+1==length,f'Inclusive span {start}–{end} = {length}')
receipt={'status':'PASS','checks_passed':len(checks),'mode':'staged' if args.staged else 'working_tree','baseline':args.baseline,'paths':paths,'source_patch_rows':39,'red_records':1638,'red_changed':39,'red_unchanged':1599,'violet_records':267,'violet_changed':32,'violet_unchanged':235,'frozen_files_unchanged':len(frozen),'calendar_coordinates_unchanged':True,'robe_annotations_unchanged':[1304,1320],'actual_vtr03':actual,'vtr07_node_stratum_route':'OPEN','checks':checks}
if args.json:
 args.json.parent.mkdir(parents=True,exist_ok=True)
 args.json.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in receipt.items() if k not in {'checks','paths'}},ensure_ascii=False,indent=2))
