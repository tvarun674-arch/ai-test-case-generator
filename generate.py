import os,sys,json
from pathlib import Path
if sys.argv[1]=='--demo':
    cases=[{'user':'standard_user','password':'secret_sauce','outcome':'success'},{'user':'locked_out_user','password':'secret_sauce','outcome':'error'}]
else:
    from google import genai
    client=genai.Client(api_key=os.environ['GEMINI_API_KEY'])
    response=client.models.generate_content(model=os.getenv('GEMINI_MODEL','gemini-3.5-flash-lite'),contents='Generate SauceDemo login test cases for: '+sys.argv[1]+'. Return JSON object with cases array; each case has user, password, outcome (success or error). Use only public demo accounts standard_user and locked_out_user, password secret_sauce. Include both outcomes.',config={'response_mime_type':'application/json'})
    cases=json.loads(response.text)['cases']
if not isinstance(cases,list) or not 0<len(cases)<=30: raise ValueError('Invalid cases')
for c in cases:
    if not all(isinstance(c[k],str) for k in ('user','password','outcome')) or c['outcome'] not in ('success','error'): raise ValueError('Invalid case')
Path('cases.json').write_text(json.dumps(cases,indent=2))
Path('test_generated.py').write_text(Path('template.txt').read_text())
