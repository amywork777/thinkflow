"""Read-only, offline category aggregation. Never exports a message, URL, name or contact.
Outputs are restricted to ~/.thinkflow/, outside every Git working tree.
No network clients, subprocess execution, keychains, credentials or document-wide crawl.
"""
import argparse,collections,email,hashlib,json,os,re,sqlite3,time,itertools
from email import policy
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
from personal.vocabulary import CATALOG,vocabulary

# Conservative exclusions run before intent matching. They also exclude relevant-but-sensitive requests.
SENSITIVE=re.compile(r'password|passwd|keychain|api.?key|access.?token|secret|private.?key|bearer |authorization|credential|recovery.?code|seed.?phrase|\b(pin|otp|ssn|bank|banking|account number|credit|debit|mortgage|loan|salary|payroll|invoice|tax|taxes|finance|financial|investment|stock|stocks|crypto|bitcoin|wallet|payment|billing|insurance|health|medical|doctor|diagnos\w*|patient|hospital|clinic|therap\w*|prescription|medication|symptom\w*|disease|cancer|pregnan\w*|period|mental health|depress\w*|anxiety|suicid\w*|pain|dental)\b|sk-[a-zA-Z0-9]{10,}',re.I)
PATTERNS={k:re.compile(v[1],re.I) for k,v in CATALOG.items() if k!='rest'}
class Aggregate:
 def __init__(self):self.counts=collections.Counter();self.by_source={};self.seen=set();self.status={}
 def add(self,text,source,fallback=None):
  if not isinstance(text,str) or not text.strip():return
  if len(text)>30000 or SENSITIVE.search(text) or 'thinkflow' in text.lower():return
  # Deduplicate only in RAM; no reversible text or source identifiers saved.
  digest=hashlib.sha256(text.strip().lower().encode()).digest()
  if digest in self.seen:return
  self.seen.add(digest);matches=[k for k,p in PATTERNS.items() if p.search(text)]
  if not matches and fallback:matches=[fallback]
  for key in matches[:3]:self.counts[key]+=1;self.by_source.setdefault(source,collections.Counter())[key]+=1
 def run(self,name,fn):
  try:fn();self.status[name]='read_only_scan_completed'
  except (OSError,sqlite3.Error,ValueError):self.status[name]='unavailable_or_unsupported; no permission changes attempted'
 def result(self):
  return {'categories':dict(self.counts.most_common()),'sources':{k:dict(v) for k,v in self.by_source.items()},'source_status':self.status,'privacy':'Aggregate fixed category counts only; no raw text, names, contacts, filenames or URLs retained. Sensitive records excluded before classification. Heuristic proxies, not inferred thoughts.'}

def content_text(value):
 if isinstance(value,str):return value
 if isinstance(value,list):return '\n'.join(x.get('text','') for x in value if isinstance(x,dict) and x.get('type') in ('text','input_text'))
 return ''

def chat_records(root,kind,agg,cutoff):
 if not root.exists():raise FileNotFoundError()
 files=sorted(root.rglob('*.jsonl'),key=lambda p:p.stat().st_mtime,reverse=True)[:1500]
 for f in files:
  if f.stat().st_mtime<cutoff or SENSITIVE.search(str(f)):continue
  with f.open(errors='replace') as stream:
   for line in stream:
    if len(line)>2000000:continue
    try:r=json.loads(line)
    except ValueError:continue
    msg=r.get('message',{})
    if kind=='claude' and r.get('type')=='user' and isinstance(msg,dict):agg.add(content_text(msg.get('content')),kind)
    if kind=='codex':
     p=r.get('payload',{})
     if r.get('type')=='event_msg' and p.get('type')=='user_message':agg.add(p.get('message'),kind)
     elif r.get('type')=='response_item' and p.get('type')=='message' and p.get('role')=='user':agg.add(content_text(p.get('content')),kind)

def connect(path):
 if not path.is_file():raise FileNotFoundError()
 return sqlite3.connect(path.resolve().as_uri()+'?mode=ro',uri=True,timeout=2)
def db_rows(path,query):
 with connect(path) as db:
  for row in db.execute(query):yield row

def transcripts(roots,agg,cutoff):
 found=False
 for root in roots:
  if not root.exists():continue
  for f in itertools.islice(root.rglob('*'),12000):
   if not f.is_file() or SENSITIVE.search(str(f)) or f.stat().st_mtime<cutoff:continue
   if f.suffix in ('.db','.sqlite','.sqlite3'):
    with connect(f) as db:
     tables=[r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")]
     for table in tables:
      if not re.fullmatch(r'[A-Za-z0-9_]+',table) or not re.search('transcript|dictation|history|recording',table,re.I):continue
      cols=[r[1] for r in db.execute(f'PRAGMA table_info("{table}")')]
      col=next((c for c in ['transcript','text','raw_text','transcription','finalText','formattedText','formatted_text'] if c in cols),None)
      if col:
       found=True
       for (text,) in db.execute(f'SELECT "{col}" FROM "{table}" ORDER BY rowid DESC LIMIT 20000'):agg.add(text,'dictation')
   elif f.suffix in ('.jsonl','.json') and re.search('transcript|dictation|recording|corpus|clips',f.name,re.I) and f.stat().st_size<20000000:
    found=True
    try:
     records=[json.loads(l) for l in f.read_text().splitlines()] if f.suffix=='.jsonl' else json.loads(f.read_text())
     if isinstance(records,dict):records=records.get('records',records.get('clips',[]))
     for r in records:
      if isinstance(r,dict):agg.add(r.get('text',r.get('transcript',r.get('transcription',''))),'dictation')
    except (ValueError,UnicodeError):pass
 if not found:raise ValueError('No supported transcript records')

def browser(home,agg):
 paths=list((home/'Library/Application Support/Google/Chrome').glob('*/History'))
 paths += [home/'Library/Safari/History.db']
 found=False
 for p in paths:
  try:
   query='SELECT url FROM history_items ORDER BY id DESC LIMIT 30000' if p.name=='History.db' else 'SELECT url FROM urls ORDER BY last_visit_time DESC LIMIT 30000'
   for (url,) in db_rows(p,query):
    u=urlsplit(url);host=(u.hostname or '').lower()
    if host not in ('www.google.com','google.com','www.bing.com','bing.com','duckduckgo.com','www.duckduckgo.com','search.yahoo.com'):continue
    q=parse_qs(u.query);text=(q.get('q') or q.get('p') or [''])[0];agg.add(text,'browser_search','find_information')
   found=True
  except (OSError,sqlite3.Error,ValueError):continue
 if not found:raise ValueError('No readable browser history')

def shell(home,agg):
 # Only classify executable verbs. Never retain command arguments, paths or values.
 with (home/'.zsh_history').open(errors='replace') as f:
  for line in f:
   if SENSITIVE.search(line):continue
   line=re.sub(r'^: \d+:\d+;','',line).strip()
   match=re.match(r'([A-Za-z][A-Za-z0-9_-]*)\b',line)
   if not match:continue
   verb=match[1];mapping={'pytest':'run_tests','unittest':'run_tests','rg':'find_information','grep':'find_information','git':'review','npm':'build_feature','uv':'build_feature','make':'build_feature'}
   if verb in mapping:
    # Counts of command verbs, deliberately not deduplicated by full commands.
    k=mapping[verb];agg.counts[k]+=1;agg.by_source.setdefault('shell_verbs',collections.Counter())[k]+=1

def notes(home,agg):
 p=home/'Library/Group Containers/group.com.apple.notes/NoteStore.sqlite'
 with connect(p) as db:
  cols={r[1] for r in db.execute('PRAGMA table_info(ZICCLOUDSYNCINGOBJECT)')};col=next((c for c in ('ZTITLE1','ZTITLE') if c in cols),None)
  if not col:raise ValueError('Unsupported notes schema')
  for (title,) in db.execute(f'SELECT {col} FROM ZICCLOUDSYNCINGOBJECT WHERE {col} IS NOT NULL LIMIT 10000'):agg.add(title,'note_titles')

def calendar(home,agg):
 candidates=[home/'Library/Calendars/Calendar Cache',home/'Library/Group Containers/group.com.apple.calendar/Calendar.sqlitedb']
 found=False
 for p in candidates:
  if not p.exists():continue
  with connect(p) as db:
   tables={r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
   for table in ('CalendarItem','Event'):
    if table not in tables:continue
    cols={r[1] for r in db.execute(f'PRAGMA table_info({table})')};col=next((c for c in ('summary','title') if c in cols),None)
    if col:
     found=True
     for (title,) in db.execute(f'SELECT {col} FROM {table} LIMIT 10000'):agg.add(title,'calendar_titles','plan_steps')
 if not found:raise ValueError('No supported calendar database')

def sent_mail(home,agg,cutoff):
 root=home/'Library/Mail';found=False
 # Inspect Sent mailboxes only. Never touch Inbox, attachments, account configuration or keychains.
 for folder in root.glob('V*/**/Sent*.mbox'):
  for f in folder.glob('**/Messages/*.emlx'):
   if f.stat().st_mtime<cutoff or f.stat().st_size>262144:continue
   found=True
   with f.open('rb') as stream:
    first=stream.readline();body=stream.read(min(int(first),262144)) if first.strip().isdigit() else first+stream.read(262144)
   msg=email.message_from_bytes(body,policy=policy.default);parts=[str(msg.get('Subject',''))]
   for part in msg.walk():
    if part.get_content_type()=='text/plain' and part.get_content_disposition()!='attachment':
     try:parts.append(part.get_content())
     except (LookupError,UnicodeError):pass
   agg.add('\n'.join(parts),'sent_mail')
 if not found:raise ValueError('No readable local sent mail')

def write_private(result,home):
 dest=(home/'.thinkflow').resolve()
 if any((parent/'.git').exists() for parent in [dest,*dest.parents]):raise ValueError('Refusing personal output inside a Git working tree')
 os.umask(0o077);dest.mkdir(mode=0o700,exist_ok=True)
 # Balance source types so a large command history does not dictate the entire vocabulary.
 scores=collections.Counter()
 for counts in result['sources'].values():
  total=sum(counts.values()) or 1
  for k,n in counts.items():scores[k]+=n/total
 selected=[k for k,_ in scores.most_common() if k not in ('rest','confirm_yes','decline_no')][:5]
 selected+=['confirm_yes','decline_no','rest']
 vocab=vocabulary(selected,'local category aggregation; fixed synthetic wording')
 for name,data in [('personal_vocab.json',vocab),('category_summary.json',result)]:
  target=dest/name;tmp=dest/(name+'.tmp');tmp.write_text(json.dumps(data,indent=2));os.chmod(tmp,0o600);tmp.replace(target)
 (dest/'.gitignore').write_text('*\n');return vocab

def main():
 p=argparse.ArgumentParser();p.add_argument('--days',type=int,default=90);a=p.parse_args();home=Path.home();agg=Aggregate();cutoff=time.time()-86400*a.days
 agg.run('claude',lambda:chat_records(home/'.claude/projects','claude',agg,cutoff));agg.run('codex',lambda:chat_records(home/'.codex/sessions','codex',agg,cutoff))
 agg.run('dictation',lambda:transcripts([home/'Library/Application Support/Wispr Flow',home/'.lipflow',home/'Library/Application Support/lipflow',home/'Desktop/Code/lipflow/data'],agg,cutoff))
 agg.run('browser_search',lambda:browser(home,agg));agg.run('shell_verbs',lambda:shell(home,agg));agg.run('note_titles',lambda:notes(home,agg));agg.run('calendar_titles',lambda:calendar(home,agg));agg.run('sent_mail',lambda:sent_mail(home,agg,cutoff))
 agg.run('sent_messages',lambda:[agg.add(text,'sent_messages') for (text,) in db_rows(home/'Library/Messages/chat.db','SELECT text FROM message WHERE is_from_me=1 AND text IS NOT NULL ORDER BY date DESC LIMIT 20000')])
 result=agg.result();vocab=write_private(result,home);print(json.dumps({'selected_categories':[i['id'] for i in vocab['intents']],'aggregate_counts':result['categories'],'source_status':result['source_status'],'private_output':'~/.thinkflow/; no raw text retained'},indent=2))
if __name__=='__main__':main()
