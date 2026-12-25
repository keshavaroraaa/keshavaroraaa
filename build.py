import json,re,os,urllib.request,sys
from pathlib import Path
from datetime import date,timedelta


def fetch():
    query="""{user(login:"keshavaroraaa"){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
    req=urllib.request.Request("https://api.github.com/graphql",json.dumps(dict(query=query)).encode(),{"Authorization":"Bearer "+os.environ["GH_TOKEN"],"Content-Type":"application/json"})
    weeks=json.load(urllib.request.urlopen(req,timeout=30))["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {d["date"]:d["contributionCount"] for w in weeks for d in w["contributionDays"]}

if len(sys.argv)>1:
    html=Path(sys.argv[1]).read_text(encoding="utf8")
    counts=dict(re.findall(r'for="(contribution-day-component-[^"]+)"[^>]*>(No|[0-9,]+) contribution',html))
    days={d:int(counts[i].replace(",","")) if counts[i]!="No" else 0 for d,i in re.findall(r'data-date="([^"]+)" id="([^"]+)"',html)}
else:
    days=fetch()
end=date.fromisoformat(max(days))
start=end-timedelta(days=181)
a=[days[str(start+timedelta(days=i))] for i in range(182)]
active=sum(bool(n) for n in a)
print(start,end,sum(a),active,max(a))
mint="#62f4ce"
violet="#af9aff"
def label(x,y,s,size=15,color="#93a7c6",weight=400):
    return f'<text x="{x}" y="{y}" font-family="monospace" font-size="{size}" fill="{color}" font-weight="{weight}">{s}</text>'
def save(name,h,s):
    Path("assets/"+name+".svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}"><rect width="960" height="{h}" rx="22" fill="#0b1224"/>{s}</svg>',encoding="utf8")
s=label(38,44,"KESHAVARORAAA   /   GITHUB",16,mint)+label(36,113,"Keshav Arora",54,"#f5f7ff",700)+label(38,157,"Full-stack development  /  Collaborative web apps",18)
for i in range(22):
    y=32+i*6
    s+=f'<path d="M600 {y} C690 {y+100} 795 {y-97} 960 {y}" stroke="{mint if i<11 else violet}" stroke-opacity=".7" fill="none" stroke-width="2"><animate attributeName="stroke-dashoffset" from="0" to="-408" dur="6s" repeatCount="indefinite"/><set attributeName="stroke-dasharray" to="380 28" begin="0s" dur="indefinite"/></path>'
save("intro",200,s)
s=label(36,46,"01   /   CONTRIBUTION CITY",18,mint,700)+label(36,91,f"{sum(a):,}",35,"white",700)+label(36,117,"contributions")+label(36,155,f"{active} active days",16,violet)+label(660,330,f"{start}   —   {end}")
def poly(points,c):
    return '<polygon points="'+' '.join(f'{x},{y}' for x,y in points)+f'" fill="{c}"/>'
for i in sorted(range(182), key=lambda j: 14*(j%7)-5*(j//7)):
    n=a[i]
    w,d=divmod(i,7)
    x=294+25*w-22*d
    y=240-5*w+14*d
    h=3+round(88*(n/max(1,max(a)))**.55)
    top,left,right=("#243753","#172742","#12203a") if not n else (mint,"#248d86","#125362") if n<max(a)*.5 else ("#d4caff","#856aec","#5344aa")
    s+=poly([(x-22,y-h+4),(x,y-h+9),(x,y+9),(x-22,y+4)],left)+poly([(x,y-h+9),(x+22,y-h-4),(x+22,y-4),(x,y+9)],right)+poly([(x-22,y-h+4),(x,y-h-9),(x+22,y-h-4),(x,y-h+9)],top)
save("city",360,s)
s=label(36,44,"02   /   THE FISH TANK",18,mint,700)+label(575,44,"26 weeks   /   one square per day")
empty=[]
for d in range(7):
    for w in (range(26) if d%2==0 else reversed(range(26))):
        x,y=55+w*34,83+d*28
        n=a[w*7+d]
        col=mint if n else "#233350"
        s+=f'<rect x="{x-13}" y="{y-10}" width="26" height="20" rx="5" fill="{col}"/>'
        if not n: empty.append((x,y))
t=max(len(empty)*.16,1)
for j,(x,y) in enumerate(empty):
    p=(j+.5)/(len(empty)+1)
    s+=f'<circle cx="{x}" cy="{y}" r="3" fill="#bac9e4"><animate attributeName="opacity" values="1;0;0" keyTimes="0;{p};1" calcMode="discrete" dur="{t}s" repeatCount="indefinite"/></circle>'
if empty:
    path="M 16 83 "+" ".join(f"L{x} {y}" for x,y in empty)+" L945 251"
    s+=f'<g><animateMotion path="{path}" rotate="auto" calcMode="linear" dur="{t}s" repeatCount="indefinite"/><path d="M-8 0L-20 -10V10Z" fill="#ff8f68"/><ellipse rx="13" ry="10" fill="#ffbe70"/><circle cx="6" cy="-2" r="2.6" fill="#141b34"/></g>'
save("tank",330,s+label(38,303,"Mint squares stay. The fish eats a dot for every day without contributions.",16))



