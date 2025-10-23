import json 
D = {'a': 100,'name':['Rani','Ravi','Kala'],'age' : [23,14,35]}

with open('Data.json','w') as fobj:
    jobj=json.dumps(D,indent=4)
    fobj.write(jobj)