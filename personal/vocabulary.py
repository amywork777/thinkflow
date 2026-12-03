"""Fixed, synthetic intent taxonomy. No personal text is needed to construct prompts."""
CATALOG = {
 'fix_bug': ('Fix the bug.', r'\b(fix|debug|repair|broken|error|bug|crash|failing)\b'),
 'build_feature': ('Build this feature.', r'\b(build|implement|create|add a|make an?|prototype)\b'),
 'explain': ('Explain how this works.', r'\b(explain|why does|how does|what does|understand)\b'),
 'summarize': ('Summarize this.', r'\b(summarize|summary|recap|key points|tldr|tl;dr)\b'),
 'shorten': ('Make this shorter.', r'\b(shorter|shorten|concise|condense|less verbose|briefly)\b'),
 'rewrite': ('Rewrite this clearly.', r'\b(rewrite|rephrase|proofread|edit this|polish|wording)\b'),
 'find_information': ('Find relevant information.', r'\b(search|look up|find|research|compare|recommend)\b'),
 'plan_steps': ('Plan the next steps.', r'\b(plan|schedule|organize|next steps|todo|to-do|meeting)\b'),
 'run_tests': ('Run the tests.', r'\b(test|tests|verify|validate|check if)\b'),
 'review': ('Review this.', r'\b(review|inspect|audit|look at)\b'),
 'continue': ('Continue the current task.', r'\b(continue|keep going|go ahead|carry on|next)\b'),
 'translate': ('Translate this.', r'\b(translate|translation)\b'),
 'confirm_yes': ('Yes.', r'^\s*(yes|yeah|yep|sure|ok|okay|approved)[.!\s]*$'),
 'decline_no': ('No.', r'^\s*(no|nope|cancel|stop)[.!\s]*$'),
 'rest': ('Rest without rehearsing a command.', r'(?!)'),
}

def vocabulary(ids,origin='synthetic example'):
 return {'schema_version':'thinkflow.intent-vocab.v1','origin':origin,
         'privacy':'Prompts are fixed synthetic templates, never copied history text.',
         'intents':[{'id':i,'prompt':CATALOG[i][0]} for i in ids]}


def validate(vocab):
 import re
 intents=vocab.get('intents',[])
 if not 3<=len(intents)<=8:raise ValueError('Use 3–8 intents including rest')
 ids=[i.get('id') for i in intents]
 if len(set(ids))!=len(ids) or 'rest' not in ids:raise ValueError('Unique IDs and a rest class are required')
 for item in intents:
  if not isinstance(item.get('id'),str) or not re.fullmatch('[a-z][a-z0-9_]{0,40}',item['id']):raise ValueError('Invalid intent ID')
  if not isinstance(item.get('prompt'),str) or not 1<=len(item['prompt'])<=180:raise ValueError('Use a short prompt')
 return vocab

def fingerprint(vocab):
 import hashlib,json
 return hashlib.sha256(json.dumps(vocab['intents'],sort_keys=True).encode()).hexdigest()
