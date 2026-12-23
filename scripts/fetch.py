"""Collect date-checked GitHub data. No credentials or repository names in the snapshot."""
import json, os, subprocess
from datetime import datetime, timedelta, date
from pathlib import Path
from collections import Counter
from zoneinfo import ZoneInfo

today=datetime.now(ZoneInfo('Asia/Kolkata')).date()
first=today.replace(month=1,day=1)
query="""query($start:DateTime!,$end:DateTime!,$calendar:DateTime!){
 user(login:"harshpreeetsingh"){
  followers{totalCount}
  year:contributionsCollection(from:$start,to:$end){
   totalCommitContributions totalRepositoryContributions
   contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}
  }
  recent:contributionsCollection(from:$calendar,to:$end){
   contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}
  }
  repositories(first:100,privacy:PUBLIC,ownerAffiliations:[OWNER]){
   totalCount nodes{isFork stargazerCount languages(first:100){totalSize edges{size node{name}}}}
  }
 }
}"""
def stamp(day):return str(day)+'T00:00:00Z'
end=str(today)+'T23:59:59Z'
resp=json.loads(subprocess.check_output([os.getenv('GH_BIN','gh'),'api','graphql','-f','query='+query,
 '-f','start='+stamp(first),'-f','end='+end,'-f','calendar='+stamp(today-timedelta(days=69))]))
if resp.get('errors'):raise ValueError('Incomplete GraphQL result')
user=resp['data']['user']
def calendar(field,begin):
 c=user[field]['contributionCalendar']
 days={v['date']:v['contributionCount'] for w in c['weeks'] for v in w['contributionDays']}
 expected=[str(begin+timedelta(days=i)) for i in range((today-begin).days+1)]
 if sorted(days)!=expected or sum(days.values())!=c['totalContributions']:raise ValueError('Incomplete contribution calendar')
 return days
days=calendar('year',first)
recent=calendar('recent',today-timedelta(days=69))
if any(days[k]!=v for k,v in recent.items() if k in days):raise ValueError('Calendar totals disagree')
repos=user['repositories']
if len(repos['nodes'])!=repos['totalCount']:raise ValueError('Repository pagination required')
sizes=Counter()
originals=0
for repo in repos['nodes']:
 if repo['isFork']:continue
 originals+=1
 languages=repo['languages']
 if sum(e['size'] for e in languages['edges'])!=languages['totalSize']:raise ValueError('Language pagination required')
 for e in languages['edges']:sizes[e['node']['name']]+=e['size']
if not sum(sizes.values()):raise ValueError('No language data')
stats=dict(Commit=user['year']['totalCommitContributions'],
           Stars=sum(repo['stargazerCount'] for repo in repos['nodes']),
           Followers=user['followers']['totalCount'],
           Repository=user['year']['totalRepositoryContributions'])
data=dict(asof=str(today),stats=stats,days=days,recent=recent,languages=dict(sizes.most_common()),repos=originals)
Path('assets/stats.json').write_text(json.dumps(data,indent=2)+'\n')
print(today,stats,sum(days.values()),dict(sizes.most_common()))
