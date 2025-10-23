import json
D = {'a':100,'name':['Rani','Mani','Jhon'],'age':[10,20,42]}
with open('data.json','w') as fobj:
    json.dump(D,fobj,indent=4)