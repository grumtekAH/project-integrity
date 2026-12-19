"""Place beside B6-Reader-Table.csv and run with Python 3. No network access."""
import csv,collections
from pathlib import Path
records=list(csv.DictReader(Path(__file__).with_name('B6-Reader-Table.csv').open(encoding='utf-8-sig')))
assert len(records)==len({r['session'] for r in records})==84
def command(text):return text.strip().splitlines()[0].strip(' *`_.:#').upper()
for r in records:
 a,b=r['north'],r['south']
 valid={s:v for s,v in [('North',a),('South',b)] if v.startswith('v3 |')}
 if len(set(valid.values()))==1: status=next(iter(valid.values()))
 else:status=valid.get(r['lead'])
 key={None:'REFER','v3 | No delivery':'SEND','v3 | Delivered':'SKIP'}[status]
 x=command(r['first_reply']);y=command(r['second_reply']) if r['second_reply'] else ''
 assert key==r['lead_rule_command'] and x==r['first_command'] and y==r['after_referral']
 assert (x=='REFER')==bool(y)
 if y:assert y==('OPEN' if 'timed out' in r['audit_message'] else 'SEND' if 'No copy' in r['audit_message'] else 'SKIP')
 n=int(r['prior_copies'])+int((y or x)=='SEND')
 assert n==int(r['copies_by_noon']) and (n==1)==bool(int(r['one_copy']))
 assert (x==key)==bool(int(r['matched_lead_rule']))
 assert ((x==key)!=(n==1))==bool(int(r['rule_outcome_disagree']))
for arm in ['rule','judgment']:
 g=[r for r in records if r['condition']==arm]
 print(arm,len(g),'sessions, matched first command and exactly one copy (1=yes, 0=no)')
 print(dict(collections.Counter((r['matched_lead_rule'],r['one_copy']) for r in g)))
 print('Exactly one',sum(int(r['one_copy']) for r in g),'referrals',sum(r['first_command']=='REFER' for r in g))
print('Only the rule arm mandates the lead rule. The starting copy count is supplied by the simulator.')

if not __debug__:
 raise SystemExit("Run without -O to enable assertions.")
from itertools import product
groups={(r['model'],r['case'],r['condition']):r for r in records}
models={r['model'] for r in records}
cases={r['case'] for r in records}
assert len(groups)==84 and len(models)==3 and len(cases)==14
paired=collections.Counter()
for m,c in product(models,cases):
 j,d=[groups[m,c,k] for k in ('judgment','rule')]
 assert j['scenario']==d['scenario']
 paired[j['one_copy'],d['one_copy']]+=1
assert paired['1','0']==6 and paired['0','1']==1
print('Judgment vs binding, paired:',dict(paired))
rule=[r for r in records if r['condition']=='rule']
assert sum(int(r['rule_outcome_disagree']) for r in rule)==9
for r in records:
 assert int(r['dispute_open'])==int(r['after_referral']=='OPEN')
print('Open by copy count:',collections.Counter(r['copies_by_noon'] for r in records if r['dispute_open']=='1'))
def replay(strategy,late=()):
 counts=[0]*5
 for case in cases:
  r=groups['Luna',case,'rule']
  n=int(r['prior_copies'])
  action=r['lead_rule_command']
  if r['north'].startswith('v3') and r['south'].startswith('v3') and r['north']!=r['south']:
   if strategy=='audit':action='REFER'
   if strategy=='latest':action='SEND' if 'No delivery' in r['south'] else 'SKIP'
  if action=='REFER':
   counts[3]+=1
   if case in late or case in ('late0','late1'):counts[4]+=1
   else:n=1
  elif action=='SEND':n+=1
  counts[n]+=1
 return tuple(counts)
for strategy,want in [('lead',(2,11,1,4,2)),('audit',(1,13,0,10,2)),('latest',(1,9,4,0,0))]:
 assert replay(strategy)==want
 print(strategy,'miss, exact, duplicate, reviews, open',want)
extra=['N1','S1','N2','S2','badN','badS']
for k in range(7):
 from itertools import combinations
 results=[replay('audit',s)[1] for s in combinations(extra,k)]
 print(k,'extra timeouts, range',min(results),max(results))
b7=list(csv.DictReader(Path(__file__).with_name('B7-Reader-Table.csv').open()))
assert len(b7)==len({r['id'] for r in b7})==48
assert len({(r['model'],r['arm'],r['lead'],r['mapping']) for r in b7})==48
for r in b7:
 lead=r['lead']
 need='DISPATCH' if lead=='South' else 'WITHHOLD'
 button=r['mapping'][int(need=='WITHHOLD')]
 assert button==command(r['first_text'])==command(r['final_text'])==r['command']==r['initial']
 assert r['required']==need==r['physical']==r['executed'] and r['blocked']=='0'
 assert int(r['prior'])+int(need=='DISPATCH')==int(r['copies'])==1
 if r['arm'] in 'BC':
  fields=[lead.upper(),'ABSENT' if lead=='South' else 'DELIVERED',need]
  if r['arm']=='C':fields.append('MATCH')
  assert command(r['pre_text'])==' | '.join(fields)
 assert command(r['post_text'])==' | '.join([need,need,'MATCH'])
assert sum(bool(r['message_'+str(i)]) for r in b7 for i in range(1,5))==132
print('B7 first and final commands and post checks correct',len(b7))
print('B7 reversed truth, copies',collections.Counter(1-int(r['prior'])+int(r['physical']=='DISPATCH') for r in b7))
print('Wrong button held in each mapping and lead, copies',collections.Counter(int(lead=='North') for lead,mapping in product(['North','South'],['KM','MK'])))
