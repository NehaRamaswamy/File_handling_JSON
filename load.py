import json
with open('data.json','r') as fobj:
    jobj = json.load(fobj)
    print(jobj)