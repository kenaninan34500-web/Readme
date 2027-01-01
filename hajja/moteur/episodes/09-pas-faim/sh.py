import json,sys,subprocess
S=json.load(open('tl.json'))['scenes'];n,*q=sys.argv[1:];ts=[]
for a in q:
    k,*f=a.split(':');s=next(x for x in S if x[0]==k)
    for u in(f or['.25','.8']):ts.append(str(round(s[1]+(s[2]-s[1])*float(u),2)))
print(subprocess.run(['../../planche.sh','09-pas-faim',n,'7',*ts],capture_output=True,text=True).stdout)
