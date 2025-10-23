import json 
with open('data.json','r') as fobj:
    pyobj = fobj.read()
    jobj = json.loads(pyobj)
    print(jobj)