"""Aggregate runs without cherry-picking individual subjects; bootstrap participant means."""
import json,collections
from pathlib import Path
import numpy as np
P=Path(__file__).parent;rows=[json.loads(l) for l in (P/'experiment_results.jsonl').read_text().splitlines()];groups=collections.defaultdict(list)
(P/'results/architecture-search.json').write_text(json.dumps([r for r in rows if r['id'].startswith('N-')],indent=2))
for r in rows:
 if 'test' not in r:continue
 key=(r['model'],r['regime'],r.get('target','selected'),r.get('montage','lab17'))
 if r['id'].startswith('N-'):continue
 groups[key].append(r)
rng=np.random.default_rng(2026);summary=[]
for key,rr in groups.items():
 a=np.array([[r['test'][f'top{k}'] for k in [1,5,10]] for r in rr]);n=len(rr);boot=np.array([a[rng.integers(n,size=n)].mean(0) for _ in range(5000)]);summary.append({'model':key[0],'regime':key[1],'target':key[2],'montage':key[3],'participants':n,'candidates':rr[0]['candidates'],'mean':dict(zip(['top1','top5','top10'],a.mean(0).tolist())),'participant_bootstrap_95ci':dict(zip(['top1','top5','top10'],np.quantile(boot,[.025,.975],axis=0).T.tolist())),'chance':rr[0]['chance'],'runs':[r['id'] for r in rr]})
(P/'results/research-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
