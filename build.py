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
svg = ["""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 310" width="960" height="310">
<defs>
<radialGradient id="sky" cx=".7" cy=".5" r=".67">
<stop stop-color="#253676"/><stop offset=".5" stop-color="#101b42"/><stop offset="1" stop-color="#060b1e"/>
</radialGradient>
<radialGradient id="halo"><stop stop-color="#ffdf90"/><stop offset=".25" stop-color="#ffbb55" stop-opacity=".38"/><stop offset="1" stop-color="#ffae48" stop-opacity="0"/></radialGradient>
<style>
text{font-family:Arial,sans-serif;fill:#fffbed}
.small{font:14px monospace;fill:#bac7e5}
.gold{fill:#ffdb91;letter-spacing:3px;font:bold 14px monospace}
@media(prefers-reduced-motion:no-preference){
.spark{animation:pulse 4s ease-in-out infinite}
@keyframes pulse{50%{opacity:.42}}
.trace{stroke-dasharray:1;animation:draw 12s ease infinite}
@keyframes draw{0%{stroke-dashoffset:1}45%,95%{stroke-dashoffset:0;opacity:1}100%{opacity:0}}
}
</style></defs>
<rect width="960" height="310" rx="20" fill="url(#sky)"/>"""]
add = svg.append
# A diffuse diagonal band of faint dust behind the activity constellation.
for i in range(850):
    x = rng.randrange(4,956)
    y = rng.randrange(5,305) if i < 310 else round(rng.gauss(155-(x-640)*.37,32))
    if 6 < y < 304 and (x > 315 or y < 26 or y > 285):
        add(f'<circle cx="{x}" cy="{y}" r="{rng.choice([.4,.6,.9])}" fill="#cedbff" opacity="{rng.choice([.2,.4,.7])}"/>')

add(f"""<title>{sum(a)} contributions across {active} active days</title>
<text x="36" y="51" class="gold">LAST 26 WEEKS</text>
<text x="33" y="122" font-size="62" font-weight="bold">{sum(a):,}</text>
<text x="36" y="150" font-size="20">contributions</text>
<text x="36" y="190" font-size="19">{active} active days</text>
<path d="M36 220H272" stroke="#485478"/>
<text x="36" y="251" class="small">{start:%d %b %Y} - {end:%d %b %Y}</text>
<text x="344" y="276" class="small">One star per active day. Larger stars mark busier days.</text>""")
# Place stars in chronological order, using separated rows for nearby days.
points = []
for i,n in enumerate(a):
    if n:
        j = len(points)
        x = round(347 + 560*j/max(1,active-1)) if active>1 else 630
        y = 48 + ((j*3 + 4) % 7)*29 + rng.randrange(-7,8)
        points.append((x,y,n,start+timedelta(days=i)))
if len(points)>1:
    path = 'M'+' L'.join(f'{x} {y}' for x,y,_,_ in points)
    add(f'<g fill="none" stroke="#ffdf9d"><path d="{path}" opacity=".22"/><path class="trace" d="{path}" pathLength="1" stroke-opacity=".64"/></g>')
for x,y,n,day in points:
    r = round(2+4*(n/max(a))**.5,1)
    add(f"""<g transform="translate({x} {y})"><title>{day} / {n}</title>
    <g class="spark" style="animation-delay:-{rng.random()*4:.2f}s">
    <circle r="{5*r}" fill="url(#halo)"/>
    <path transform="scale({r})" d="M0 -2.8L.32 -.32 2 0 .32 .32 0 2.8 -.32 .32 -2 0 -.32 -.32Z" fill="#ffe4a2"/></g>
    <circle r="{r}" fill="#ffda82"/><circle r="{r*.55}" fill="#fff9df"/></g>""")
add('</svg>')
Path('assets/galaxy.svg').write_text('\n'.join(svg),encoding='utf8')
