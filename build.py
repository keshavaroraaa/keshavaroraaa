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
from random import Random

rng = Random(26)
svg = ["""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1104" height="368" viewBox="0 0 1104 368">
<defs>
<clipPath id="frame"><rect width="1104" height="368" rx="24"/></clipPath>
<radialGradient id="cloud"><stop stop-color="#4341bd" stop-opacity=".19"/><stop offset="1" stop-color="#191c71" stop-opacity="0"/></radialGradient>
<radialGradient id="fire"><stop stop-color="#fff"/><stop offset=".12" stop-color="#ffbc51" stop-opacity=".84"/><stop offset=".38" stop-color="#ff921a" stop-opacity=".22"/><stop offset="1" stop-color="#ff8e21" stop-opacity="0"/></radialGradient>
<linearGradient id="trail"><stop stop-color="#ffcc80"/><stop offset="1" stop-color="#ffb856" stop-opacity="0"/></linearGradient>
<path id="star" d="M0 -11Q1 -1 10 0Q1 1 0 11Q-1 1 -10 0Q-1 -1 0 -11"/>
<g id="blue"><circle r="11" fill="url(#cloud)"/><use xlink:href="#star" transform="scale(.31)" fill="#91bdff"/><circle r="1" fill="#d8ebff"/></g>
<style>
text{font-family:Arial,sans-serif;fill:#fff9e9}
@media(prefers-reduced-motion:no-preference){
.light{animation:shine 3.8s ease-in-out infinite}
@keyframes shine{50%{opacity:.48}}
.tail{animation:fly 8s linear infinite}
@keyframes fly{0%,25%,100%{opacity:0}4%,16%{opacity:1}25%,100%{transform:translate(-135px,60px)}}
.trace{animation:draw 10s ease-in-out infinite;stroke-dasharray:1}
@keyframes draw{0%{stroke-dashoffset:1}42%,93%{stroke-dashoffset:0;opacity:1}100%{opacity:0}}
}
</style></defs><g clip-path="url(#frame)"><rect width="1104" height="368" fill="#020413"/>"""]
add=svg.append
# Dust follows a broken diagonal band across the night sky.
for i in range(145):
    x=rng.randrange(900)
    y=341-.39*x-24*__import__('math').sin(x/95)+rng.gauss(0,15)
    add(f'<ellipse cx="{x}" cy="{y:.0f}" rx="{rng.randrange(15,92)}" ry="{rng.randrange(9,36)}" fill="url(#cloud)"/>')
for radius,count,opacity in [(.4,4600,.34),(.8,800,.26),(1.2,190,.19)]:
    dots=[]
    for i in range(count):
        x=rng.randrange(1104)
        y=rng.randrange(368) if i%9==0 else round(341-.39*x-24*__import__('math').sin(x/95)+rng.gauss(0,24))
        if 0<y<368:
            dots.append(f'M{x} {y}h.1')
    add(f'<path stroke="#828bff" stroke-opacity="{opacity}" stroke-width="{2*radius}" stroke-linecap="round" d="{"".join(dots)}"/>')
add("""<text x="31" y="51" font-size="46" font-weight="bold">Contribution Galaxy</text>
<text x="1078" y="37" text-anchor="end" letter-spacing="1" style="font:18px monospace;fill:#a6c9f4">LAST 26 WEEKS</text>
<g transform="translate(810 48) rotate(-24)"><g class="tail"><path d="M0 0L104 -1H0Z" fill="url(#trail)"/><circle r="9" fill="url(#fire)"/><ellipse rx="4" ry="1.3" fill="#fff6cc"/></g></g>""")
for x,y in [(539,13),(611,32),(887,61),(1078,73),(539,308),(737,305)]:
    add(f'<use xlink:href="#star" transform="translate({x} {y}) scale(.56)" fill="#adc8ff"/>')
def pos(col,row):
    return 50+40*col,89+30*row
for col in range(26):
    for row in range(7):
        x,y=pos(col,row)
        add(f'<use xlink:href="#blue" x="{x}" y="{y}"/>')
# The first three constellations follow the artwork. Additional days fill unused stars.
groups=[[(1,4),(2,3),(3,2),(4,1),(5,3),(6,4)],
        [(12,3),(13,2),(14,3),(13,4)],
        [(19,5),(20,5),(21,3),(23,2),(24,1)]]
used=set(sum(groups,[]))
for row in range(7):
    for col in range(0,26,5):
        groups.append([(c,row) for c in range(col,min(col+5,26)) if (c,row) not in used])
activity=iter((start+timedelta(days=i),n) for i,n in enumerate(a) if n)
from itertools import islice
for index,group in enumerate(groups):
    stars=list(zip([pos(*v) for v in group],islice(activity,len(group))))
    if not stars:
        continue
    if len(stars)>1:
        d='M'+'L'.join(f'{x} {y}' for (x,y),_ in stars)
        if index==1 and len(stars)==4:
            d+='Z'
        add(f'<g stroke="#ffcf79" fill="none"><path d="{d}" opacity=".3"/><path class="trace" d="{d}" pathLength="1"/></g>')
    for (x,y),(day,n) in stars:
        scale=.75+.52*(n/max(a))**.5
        add(f'<g transform="translate({x} {y}) scale({scale:.2f})"><title>{day} / {n}</title><circle class="light" style="animation-delay:-{rng.random()*4:.2f}s" r="22" fill="url(#fire)"/><use xlink:href="#star" fill="#ffe2a0"/><circle r="2.3" fill="white"/></g>')
add(f"""<text x="32" y="341" font-size="21"><tspan font-weight="bold" font-size="32">{sum(a):,}</tspan> contributions <tspan fill="#aaacc4">  |  </tspan><tspan font-weight="bold" font-size="32">{active}</tspan> active days</text>
<use xlink:href="#star" x="818" y="332" fill="#ffcf77"/>
<text x="839" y="337" font-size="16">Brighter stars mark busier days</text></g></svg>""")
Path('assets/galaxy.svg').write_text('\n'.join(svg),encoding='utf8')
