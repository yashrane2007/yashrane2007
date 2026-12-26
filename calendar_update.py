import json,os,urllib.request
from pathlib import Path
def render(cal):
 s='<svg xmlns="http://www.w3.org/2000/svg" width="960" height="250" viewBox="0 0 960 250"><rect width="960" height="250" rx="16" fill="#090909"/><text x="36" y="54" fill="white" font-family="sans-serif" font-size="25">'+str(cal['totalContributions'])+' contributions in the last year</text>'
 for i,w in enumerate(cal['weeks']):
  for d in w['contributionDays']:
   n=d['contributionCount']
   v=31 if not n else min(245,85+int(53*n**.5))
   s+=f'<rect x="{36+16.5*i}" y="{84+20*d["weekday"]}" rx="3" width="13" height="16" fill="rgb({v},{v},{v})"><title>{d["date"]} · {n}</title></rect>'
 return s+'</svg>'
if __name__=='__main__':
 q='query {user(login:"yashrane2007"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount}}}}}}'
 req=urllib.request.Request('https://api.github.com/graphql',json.dumps(dict(query=q)).encode(),{'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
 cal=json.load(urllib.request.urlopen(req,timeout=30))['data']['user']['contributionsCollection']['contributionCalendar']
 Path('assets/activity.svg').write_text(render(cal))
