# Instance FG-B14DC874E7. Reconciled per brief: Section G waives F (J18 may use M5); E is guidance only; E2 is exact M1 count.
from ortools.sat.python import cp_model
cost={'J1':[3,10,7,12,11,8],'J2':[2,8,9,9,11,10],'J3':[9,10,7,1,9,10],'J4':[7,11,13,10,1,12],'J5':[13,8,3,9,13,12],
'J6':[9,9,13,7,1,2],'J7':[11,1,10,13,7,8],'J8':[1,7,13,7,9,13],'J9':[13,13,3,11,11,7],'J10':[8,7,12,1,9,11],
'J11':[12,11,13,7,1,13],'J12':[9,7,2,9,8,11],'J13':[8,1,12,12,8,9],'J14':[13,13,9,1,12,13],'J15':[10,12,9,10,10,2],
'J16':[8,8,12,9,1,7],'J17':[9,2,13,11,13,7],'J18':[11,10,7,10,1,7]}
elig={'J1':'1235','J2':'1235','J3':'124','J4':'3456','J5':'35','J6':'356','J7':'236','J8':'1456','J9':'356',
'J10':'1234','J11':'235','J12':'2345','J13':'1234','J14':'24','J15':'1346','J16':'2345','J17':'12','J18':'456'}
conf=[('J4','J7'),('J14','J5'),('J5','J6'),('J10','J2'),('J10','J12')]
prec=[('J8','J16'),('J9','J15'),('J7','J16'),('J2','J17')]
jobs=list(cost); L=range(6)
m=cp_model.CpModel()
x={(j,l):m.NewBoolVar(f'{j}_{l}') for j in jobs for l in L}
for j in jobs:
    for l in L:
        if str(l+1) not in elig[j]: m.Add(x[j,l]==0)
    m.AddExactlyOne(x[j,l] for l in L)
for l in L: m.Add(sum(x[j,l] for j in jobs)<=4)
m.Add(sum(x[j,0] for j in jobs)==3)           # E2: M1 exactly 3
for a,b in conf:
    for l in L: m.AddBoolOr([x[a,l].Not(),x[b,l].Not()])
ln={j:sum(l*x[j,l] for l in L) for j in jobs}
for a,b in prec: m.Add(ln[a]<ln[b])           # lower index = higher tier
obj=sum(cost[j][l]*x[j,l] for j in jobs for l in L)
m.Add(obj<=29); m.Minimize(obj)
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=60
st=s.Solve(m)
print(s.StatusName(st), 'cost', s.ObjectiveValue() if st in (cp_model.OPTIMAL,cp_model.FEASIBLE) else None)
assign={j:f'M{l+1}' for j in jobs for l in L if s.Value(x[j,l])}
print(assign)
import json; json.dump({'assignment':assign,'objective':int(s.ObjectiveValue())},open('formaliser_answer.json','w'))
