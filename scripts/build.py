import json
from html import escape
from pathlib import Path
from datetime import date,timedelta
A=Path('assets')
data=json.loads((A/'stats.json').read_text())
days=data['days']
recent=data['recent']
end=date.fromisoformat(data['asof'])
colors=['#0d1117','#033a16','#196c2e','#2ea043','#56d364']
bg,deep,mid,green,light=colors
white='#eff5fa'
gray='#adb8c3'
dim='#182129'
line='#303a43'
out=[]
def add(value):out.append(value)
def rect(x,y,w,h,c,r=0):
 add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
def txt(x,y,value,size=17,c=white,bold=False,anchor='start'):
 add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(str(value))}</text>')
def reveal(delay):
 add(f'<g class="reveal" style="animation-delay:{delay}ms">')
def close():add('</g>')
def heading(x,y,name):
 rect(x,y-13,10,10,light,1)
 txt(x+20,y,name,18,light,True)
def rule(y):rect(36,y,888,1,line)
def svg(w,h,title,desc):
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" font-family="ui-monospace, SFMono-Regular, Consolas, Liberation Mono, monospace"><title>{escape(title)}</title><desc>{escape(desc)}</desc>'
work=[
 ('ReplayGate','Compare prompt changes','Regression checks'),
 ('MetricDesk','Query CSVs in plain English','Semantic matching'),
 ('PRTC Alert','Punjab bus disruption alerts','Web Push'),
 ('Fieldwork','Six debugging interviews','Web Workers'),
 ('KapSync','Cadet schedules and duties','Python + MySQL')]
stats=[data['stats'][k] for k in ('Commit','Stars','Followers','Repository')]
total=sum(days.values())
active=sum(v>0 for v in days.values())
last=sum(recent.values())
names=['Commits','Total stars','Followers','Repos created']
langs=data['languages']
amount=sum(langs.values())
shares=list(langs.items())[:5]
if len(langs)>5:shares.append(('Other',sum(list(langs.values())[5:])))
pct=[n*100/amount for _,n in shares]
desc=f"Harshpreet Singh. Applied AI and backend engineering. {total} contributions across {active} active days in {end.year}."
add(svg(960,1292,'Harshpreet Singh · GitHub profile',desc))
add("""<style>@media (prefers-reduced-motion:no-preference){
.reveal{animation:build .38s ease-out backwards}
@keyframes build{from{opacity:0;transform:translateY(5px)}to{opacity:1;transform:translateY(0)}}
}</style>
<defs><radialGradient id="glow"><stop stop-color="#033a16"/><stop offset="1" stop-color="#0d1117"/></radialGradient></defs>""")
rect(.5,.5,959,1291,bg,9)
add('<rect x=".5" y=".5" width="959" height="1291" rx="9" fill="none" stroke="#303a43"/>')
add('<circle cx="155" cy="144" r="142" fill="url(#glow)"/>')
grid=(A/'portrait.txt').read_text().splitlines()
tones=['', '#032510','#033a16','#095021','#196c2e','#218638','#2ea043','#41b957','#56d364','#89e68f']
for band in range(15):
 reveal(220+band*46)
 for i in range(1,len(tones)):
  path=''.join(f'M{34+x*2} {20+y*2}h1.88v1.88h-1.88z' for y,row in enumerate(grid) for x,c in enumerate(row) if int(c)==i and (x*17+y*7)%15==band)
  if path:add(f'<path fill="{tones[i]}" d="{path}"/>')
 close()
txt(300,57,'@harshpreeetsingh  /  INDIA',17,gray)
font={'H':[17,17,17,31,17,17,17],'A':[14,17,17,31,17,17,17],'R':[30,17,17,30,20,18,17],'S':[15,16,16,14,1,1,30],'P':[30,17,17,30,16,16,16],'E':[31,16,16,30,16,16,31],'T':[31,4,4,4,4,4,4]}
for n,letter in enumerate('HARSHPREET'):
 for y,bits in enumerate(font[letter]):
  for x in range(5):
   lit=bits&(16>>x)
   if lit:reveal(42*n+(x*47+y*29+n*11)%370)
   rect(300+n*63+x*10.5,82+y*13,9,11,colors[2+(x*3+y*5+n*7)%3] if lit else '#141c23',1.4)
   if lit:close()
reveal(460)
txt(300,211,'Harshpreet Singh',22,white,True)
txt(300,242,'Applied AI  /  Backend Engineering',20,light,True)
close()
rule(278)
reveal(630)
heading(44,318,'SELECTED WORK')
txt(647,318,'FOCUS',16,gray)
rect(49,354,2,184,mid)
close()
for i,(name,what,tech) in enumerate(work):
 reveal(740+i*90)
 y=362+i*46
 rect(43,y-13,14,14,light if not i else green,2)
 if not i:rect(46,y-10,8,8,bg)
 txt(76,y,name,18,white,True)
 txt(300,y,what,17,gray)
 txt(647,y,tech,17,gray)
 close()
rule(580)
reveal(1020)
heading(44,619,'LANGUAGES & STACK')
close()
for i,(name,c,path) in enumerate(json.loads((A/'icons.json').read_text())):
 x=98+109*(i%8)
 y=648+85*(i//8)
 reveal(1090+28*i)
 color={'Ollama':'EAF0F5','CSS':'A58BEF','MySQL':'54A4C8','SQLite':'58ACDD','FastAPI':'26BBA8','Python':'579DD3'}.get(name,c)
 add(f'<path fill="#{color}" transform="translate({x-17} {y}) scale(1.42)" d="{path}"/>')
 txt(x,y+59,name,15,gray,False,'middle')
 close()
rule(824)
reveal(1400)
heading(44,864,'GITHUB ACTIVITY')
txt(915,864,end.strftime('AS OF %b %d, %Y').upper(),16,gray,False,'end')
close()
for i,num in enumerate(stats):
 reveal(1460+i*75)
 x=53+222*i
 if i:rect(x-26,891,1,60,line)
 txt(x,926,f'{num:,}',36,white,True)
 txt(x,958,names[i],16,gray)
 close()
rule(986)
reveal(1650)
heading(44,1026,'LANGUAGE SHARE')
heading(514,1026,'CONTRIBUTIONS')
close()
palette=[light,green,mid,deep,'#628a72','#414e57']
for i,(name,n) in enumerate(shares):
 reveal(1720+i*60)
 y=1055+i*32
 rect(268,y,12,12,palette[i],2)
 txt(291,y+12,name,16,gray)
 txt(465,y+12,f'{pct[i]:.1f}%',16,white,True,'end')
 close()
for row in range(20):
 reveal(1660+row*22)
 for col in range(20):
  i=next(i for i in range(len(shares)) if row*20+col<round(sum(pct[:i+1])*4))
  rect(44+col*10,1055+row*10,8.5,8.5,palette[i],1)
 close()
reveal(1760)
txt(514,1081,f'{total:,}',35,white,True)
txt(515,1107,'this year',15,gray)
txt(751,1074,f'{active} active days',18,light,True)
txt(751,1106,f'{last} in 10 weeks',16,gray)
close()
peak=max(recent.values()) or 1
for col in range(10):
 reveal(1820+col*33)
 for row,v in enumerate(list(recent.values())[col*7:col*7+7]):
  rect(515+col*18,1126+row*18,15,15,colors[min(4,1+int(4*(v-1)/peak))] if v else dim,2)
 close()
reveal(2010)
txt(750,1164,'Less',14,gray)
for i,c in enumerate([dim]+colors[1:]):rect(751+i*20,1176,16,16,c,2)
txt(861,1190,'More',14,gray)
txt(44,1276,'Code bytes · public, non-fork repos',14,gray)
txt(514,1276,((end-timedelta(days=69)).strftime('%b %d')+' – '+end.strftime('%b %d')),14,gray)
close()
add('</svg>')
(A/'profile.svg').write_text('\n'.join(out)+'\n')
buttons=[('Portfolio','https://harshpreeetsingh.github.io/Fieldwork/portfolio.html'),('LinkedIn','https://www.linkedin.com/in/harshpreeetsingh'),('ReplayGate','https://replaygate-ai.kindly-snowboard.workers.dev/'),('MetricDesk','https://metricdesk-ai.kindly-snowboard.workers.dev/'),('PRTC Alert','https://prtc-alerts.kindly-snowboard.workers.dev/')]
intro = '# Harshpreet Singh\n\nBackend & applied AI · B.E. Computer Science and Engineering, Thapar 2026\n\n[Portfolio](https://harshpreeetsingh.github.io/Fieldwork/portfolio.html) · [Résumé (PDF)](https://harshpreeetsingh.github.io/Fieldwork/Harshpreet-Singh-Resume.pdf) · [LinkedIn](https://www.linkedin.com/in/harshpreeetsingh)\n\nI build tools for evaluating models and shipping software. Try the [interactive latency comparison](https://harshpreeetsingh.github.io/Fieldwork/portfolio.html) or browse [GitStore](https://harshpreeetsingh.github.io/Git-Store/app/).\n\n**Merged contributions** · [Flask-Babel formatting fix](https://github.com/python-babel/flask-babel/pull/254) · [Verity input validation](https://github.com/Wareeday/Verity-LLM-Verification/pull/24) · [Verity API errors](https://github.com/Wareeday/Verity-LLM-Verification/pull/25)\n\n'
md=intro.splitlines()+['<picture>','  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile.png">',f'  <img src="./assets/profile.svg" width="100%" alt="{desc}">','</picture>','','<p align="center">']
for name,url in buttons:
 file=name.lower().replace(' ','-')+'.svg'
 out=[svg(146,40,name,'Open '+name)]
 rect(0,0,146,40,deep,7)
 txt(73,25,name+' ↗',15,'#9cf6aa',True,'middle')
 add('</svg>')
 (A/file).write_text(''.join(out)+'\n')
 md.append(f'  <a href="{url}"><img src="./assets/{file}" alt="{name}" width="17%"></a>')
md+=['</p>','','<details>','<summary>Projects, stack and GitHub stats in plain text</summary>','',desc,'']
md+=['- **'+name+'** — '+what+' · '+tech for name,what,tech in work]
md+=['','Stack includes '+', '.join(i[0] for i in json.loads((A/'icons.json').read_text()))+'.','',f'From January 1 through {end:%B %d, %Y}, GitHub recorded {stats[0]} commits and {stats[3]} repositories created. My public repositories have {stats[1]} stars in total, and my GitHub profile has {stats[2]} followers.', '',f'Language share by code bytes across {data["repos"]} public, non-fork repositories. '+', '.join(f'{k} {v*100/amount:.1f}%' for k,v in langs.items())+'.', '',f'The last 10 weeks account for {last} contributions. Weekly totals from oldest to newest are '+', '.join(str(sum(list(recent.values())[i:i+7])) for i in range(0,70,7))+'.','','[Card inspiration](https://kbtech.ca/guide) · [Stack icons](https://simpleicons.org/)','','</details>','']
Path('README.md').write_text('\n'.join(md))
