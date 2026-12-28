import json,os,subprocess,re,xml.etree.ElementTree as ET
from pathlib import Path
for path in Path('assets').glob('*.svg'):
 raw=path.read_text()
 if re.search(r'@import|@font-face|url\((?!#)|\shref=|\son\w+=',raw,re.I):raise ValueError(path)
 root=ET.fromstring(raw)
 if any(n.tag.split('}')[-1] not in ('svg','g','title','desc','path','text','rect','circle','defs','style','radialGradient','stop') for n in root.iter()):raise ValueError(path)
stats=json.loads(Path('assets/stats.json').read_text())
content=Path('assets/profile.svg').read_text()
for v in [*stats['stats'].values(),sum(stats['days'].values())]:
 if f'>{v:,}</text>' not in content:raise ValueError('Stat mismatch')
vals=list(stats['languages'].values())
for v in vals[:5]+([sum(vals[5:])] if len(vals)>5 else []):
 if f'>{100*v/sum(vals):.1f}%</text>' not in content:raise ValueError('Share mismatch')
md=Path('README.md').read_text()
rendered=subprocess.check_output([os.getenv('GH_BIN','gh'),'api','markdown','--input','-'],input=json.dumps(dict(text=md,mode='gfm',context='harshpreeetsingh/harshpreeetsingh')).encode()).decode()
if '<picture' not in rendered or 'prefers-reduced-motion' not in rendered or rendered.count('<img')!=7 or 'alt="Profile views"' not in rendered or not all(link in rendered for link in re.findall(r'href="([^"]+)"',md)):raise ValueError('Markdown check failed')
print('SVG, stats, responsive picture and five links verified')
