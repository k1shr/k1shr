import os,json,sys,urllib.request,datetime
sys.path.insert(0,os.path.dirname(__file__))
import lib
from lib import *
lib.OUT='dist'
Q='''{user(login:"k1shr"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}
repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){nodes{stargazerCount primaryLanguage{name}}}}}'''
def fetch():
    r=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':Q}).encode(),{'Authorization':'bearer '+os.environ['GITHUB_TOKEN']})
    return json.load(urllib.request.urlopen(r))['data']['user']
def build(u):
    cal=u['contributionsCollection']['contributionCalendar'];weeks=cal['weeks']
    days=[d['contributionCount'] for w in weeks for d in w['contributionDays']]
    best=run=0
    for n in days: run=run+1 if n else 0;best=max(best,run)
    cur=0
    for n in reversed(days if days[-1] else days[:-1]):
        if not n: break
        cur+=1
    repos=u['repositories']['nodes'];langs={}
    for r in repos:
        if r['primaryLanguage']: k=r['primaryLanguage']['name'];langs[k]=langs.get(k,0)+1
    b=panel(850,390)+mono(30,46,'Last twelve months',AC,10)+T(28,112,f"{cal['totalContributions']:,}",S,66,TX)+T(30,140,'contributions on GitHub',S,16,MU)
    for i,(v,k) in enumerate([(cur,'Day streak'),(best,'Best streak'),(sum(r['stargazerCount'] for r in repos),'Stars')]):
        b+=T(30+i*90,188,str(v),S,30,TX)+mono(30+i*90,208,k,MU,8)
    total=sum(langs.values()) or 1
    b+=mono(30,228,'What I build in  ·  by repo',MU,8)
    for i,(k,v) in enumerate(sorted(langs.items(),key=lambda x:-x[1])[:4]):
        y=250+i*28;b+=T(30,y,k,M,11,TX)+line(130,y-4,240,y-4,LN,5)+line(130,y-4,130+110*v/total,y-4,AC,5)+T(250,y,f'{100*v/total:.0f}%',M,10,MU)
    top=max(days) or 1
    def poly(p,c): return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x,y in p)}Z" fill="{c}"/>'
    for i,w in enumerate(weeks):
        for j,d in enumerate(w['contributionDays']):
            n=d['contributionCount'];x=370+i*8-j*9;y=100+i*4.3+j*4.5;h=2+(55*(n/top)**.6 if n else 0)
            cs=('#4c6b24','#6d9933','#b8f35a') if n else ('#161a13','#1b2017','#232a1e')
            b+=poly([(x-8,y),(x,y+4),(x,y+4-h),(x-8,y-h)],cs[0])+poly([(x,y+4),(x+7,y),(x+7,y-h),(x,y+4-h)],cs[1])+poly([(x-8,y-h),(x,y+4-h),(x+7,y-h),(x-1,y-4-h)],cs[2])
    j=len(weeks[-1]['contributionDays'])-1;tx=370+(len(weeks)-1)*8-j*9;ty=100+(len(weeks)-1)*4.3+j*4.5
    b+=line(tx,ty-92,tx,ty-64,MU)+mono(tx-18,ty-98,'Today',TX,8)
    b+=mono(718,368,'Less',MU,8)+''.join(f'<rect x="{752+k*12}" y="360" width="9" height="9" fill="{c}"/>' for k,c in enumerate(['#232a1e','#4c6b24','#6d9933','#b8f35a']))+mono(804,368,'More',MU,8)
    b+=mono(370,368,'One tower per day  ·  '+datetime.date.today().isoformat(),MU,9)
    os.makedirs('dist',exist_ok=True);save('activity',850,390,b,'GitHub contribution stats')
if __name__=='__main__': build(fetch())
