from itertools import permutations
for p in permutations(range(10),8):
    d=dict(zip("SENDMORE",p))
    if d['S']==0 or d['M']==0:
        continue
    send=1000*d['S']+100*d['E']+10*d['N']+d['D']
    more=1000*d['M']+100*d['O']+10*d['R']+d['E']
    money=10000*d['M']+1000*d['O']+100*d['N']+10*d['E']+d['y']
    if send+more==money:
    print(send,"+",more,"=",money)
    break
