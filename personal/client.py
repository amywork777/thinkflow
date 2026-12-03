"""Draft-only Claude/OpenAI-compatible message adapter. Never calls a service or takes action."""
def proposed_message(intent):
 if intent.get('abstained',True) or intent.get('synthetic',True) or not intent.get('instruction'):
  return {'messages':[],'requires_human_confirmation':True,'reason':'No eligible candidate'}
 return {'messages':[{'role':'user','content':str(intent['instruction'])}],
         'requires_human_confirmation':True,'automatic_execution_allowed':False,
         'notice':'Show as a suggestion; a decoded yes is not user authorization.'}
