"""Optional local language model verbalizer. No EEG or JSON leaves this machine."""
import os,json,argparse
from pathlib import Path
os.environ['HF_HOME']=str(Path(__file__).parent/'.cache/hf')
p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('--output',default='description.json');a=p.parse_args();r=json.loads(Path(a.input).read_text())
# Ground truth is deliberately excluded from the language model prompt.
names=[c['concept'] for c in r['concepts'][:3]]
from transformers import AutoTokenizer,AutoModelForSeq2SeqLM
import torch
torch.set_num_threads(1)
tokenizer=AutoTokenizer.from_pretrained('google/flan-t5-small');model=AutoModelForSeq2SeqLM.from_pretrained('google/flan-t5-small');model.eval()
prompt='Write one cautious sentence describing uncertain image retrieval candidates: '+', '.join(names)+'. These are guesses about a viewed image, not thoughts. Do not add details.'
with torch.inference_mode():ids=model.generate(**tokenizer(prompt,return_tensors='pt'),max_new_tokens=64,do_sample=False)
draft=tokenizer.decode(ids[0],skip_special_tokens=True)
result={'model':'google/flan-t5-small','input_concepts':names,'unvalidated_llm_draft':draft,'description':'The EEG retrieval suggests '+', '.join(names)+' as uncertain visual candidates. This does not establish what the person was thinking.','description_source':'constrained template; model draft retained separately because factual faithfulness is not guaranteed','used_ground_truth':False}
Path(a.output).write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
