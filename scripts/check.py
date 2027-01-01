import json,os,subprocess,re,xml.etree.ElementTree as ET
from pathlib import Path
md=Path("README.md").read_text()
paths=re.findall(r'src="([^"]+)"',md)
for path in map(Path,paths):
 if not path.is_file():raise ValueError(path)
 if path.suffix!='.svg':continue
 raw=path.read_text()
 if re.search(r'@import|@font-face|url\((?!#)|\son\w+=',raw,re.I):raise ValueError(path)
 for node in ET.fromstring(raw).iter():
  if node.tag.split('}')[-1].lower() in ('script','foreignobject','image'):raise ValueError(path)
stats=json.loads(Path('assets/stats.json').read_text())
content=Path('assets/activity.svg').read_text()
for v in [stats['stats']['Stars'],stats['stats']['Followers'],sum(stats['recent'].values()),sum(x>0 for x in stats['recent'].values())]:
 if f'>{v:,}</text>' not in content:raise ValueError('Stat mismatch')
rendered=subprocess.check_output([os.getenv('GH_BIN','gh'),'api','markdown','--input','-'],input=json.dumps(dict(text=md,mode='gfm',context='harshpreeetsingh/harshpreeetsingh')).encode()).decode()
if rendered.count('<img')!=len(paths)+1 or 'alt="Profile views"' not in rendered or not all(link in rendered for link in re.findall(r'href="([^"]+)"',md)):raise ValueError('Markdown check failed')
print('Verified Markdown, links, stats and',len(paths),'local images')
