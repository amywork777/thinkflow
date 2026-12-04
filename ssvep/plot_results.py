"""Public aggregate figure only; never reads personal histories or raw EEG."""
import os
os.environ.setdefault('MPLCONFIGDIR','.cache/matplotlib')
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parents[1];r=json.loads((P/'results/ssvep-benchmark.json').read_text())
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'#f5f5ef','axes.facecolor':'#f5f5ef'})
fig,axes=plt.subplots(1,2,figsize=(10,4.5))
for c,color in zip((2,4,6,8),('#9c755f','#75a080','#386c71','#293d34')):
 rr=[x for x in r['groups'] if x['method']=='fbcca' and x['channels']==c];xx=[x['window_s'] for x in rr]
 axes[0].plot(xx,[x['accuracy']*100 for x in rr],'-o',color=color,label=f'{c} channels');axes[1].plot(xx,[x['itr_plus_1s_overhead_bits_min'] for x in rr],'-o',color=color)
axes[0].axhline(100/7,color='#777777',ls='--',lw=1,label='Chance: 14.3%');axes[0].set(ylabel='Accuracy (%)',ylim=(0,105),title='Held-out target accuracy');axes[1].set(ylabel='Estimated bits/min',ylim=(0,None),title='Offline ITR · window + 1 second')
for ax in axes:ax.set(xlabel='EEG window (seconds)',xticks=[.5,1,2,3]);ax.grid(axis='y',alpha=.2)
axes[0].legend(fontsize=8,loc='lower right');fig.suptitle('Thinkflow · FBCCA · seven-target laboratory pilot',fontsize=16,y=.98)
fig.text(.05,.035,'10 participants · 14 test trials/person · 8 experienced users\nNo rest rejection, wearable validation, or measured dwell/confirmation throughput.',fontsize=9,color='#555555')
fig.tight_layout(rect=[0,.14,1,.93]);fig.savefig(P/'results/ssvep-window-channels.png',dpi=180);fig.savefig(P/'results/ssvep-window-channels.svg');print('Saved aggregate SSVEP figure')

p=P/'results/ssvep-window-channels.svg';p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n')
