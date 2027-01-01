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
def svg(w,h,title,desc):
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" font-family="ui-monospace, SFMono-Regular, Consolas, Liberation Mono, monospace"><title>{escape(title)}</title><desc>{escape(desc)}</desc>'
total=sum(recent.values())
active=sum(v>0 for v in recent.values())
stats=[data['stats'][k] for k in ('Commit','Stars','Followers','Repository')]
add(svg(820,130,'GitHub activity',str(end)))
rect(0,0,820,130,bg,10)
for j,(label,num) in enumerate([('Contributions',total),('Active days',active),('Stars',stats[1]),('Followers',stats[2])]):
 x=102+205*j
 if j:rect(x-102,28,1,74,line)
 txt(x,61,f'{num:,}',36,light,True,'middle')
 txt(x,95,label,17,gray,False,'middle')
(A/'activity.svg').write_text(''.join(out)+'</svg>')
intro=Path('scripts/intro.md').read_text().rstrip()
Path('README.md').write_text(intro+f'''

## GitHub activity

<img width="100%" src="assets/activity.svg" alt="{total} contributions, {active} active days, {stats[1]} stars and {stats[2]} followers">

<sub>Contributions and active days over the last {len(recent)} days through {end:%d %b %Y} · [Devicon](https://github.com/devicons/devicon) · [Lobe Icons](https://github.com/lobehub/lobe-icons) · [Simple Icons](https://simpleicons.org/)</sub>

![Profile views](https://komarev.com/ghpvc/?username=harshpreeetsingh&label=Profile%20views&color=1f6feb&style=flat)
''')
