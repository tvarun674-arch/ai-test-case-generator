import os,sys,json
from pathlib import Path
if sys.argv[1]=='--demo':
    cases=[{'user':'standard_user','password':'secret_sauce','outcome':'success'},{'user':'locked_out_user','password':'secret_sauce','outcome':'error'}]
else:
    from openai import OpenAI
    r=OpenAI().chat.completions.create(model=os.environ['OPENAI_MODEL'],response_format={'type':'json_object'},messages=[{'role':'system','content':'Return JSON object with cases array. Each case has user, password, outcome (success or error). Only SauceDemo public demo accounts. No code.'},{'role':'user','content':sys.argv[1]}]);cases=json.loads(r.choices[0].message.content)['cases']
if not isinstance(cases,list) or not 0<len(cases)<=30: raise ValueError('Invalid cases')
for c in cases:
    if not all(isinstance(c[k],str) for k in ('user','password','outcome')) or c['outcome'] not in ('success','error'): raise ValueError('Invalid case')
Path('cases.json').write_text(json.dumps(cases,indent=2))
Path('test_generated.py').write_text(Path('template.txt').read_text())
