from pathlib import Path
from html import escape
import math,textwrap
def save(id,w,h,s):
 Path('assets/'+id+'.svg').write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><style>text{{font-family:Arial,sans-serif;fill:#fafafa}}.sub{{fill:#b7b7bb}}.tag{{font-family:monospace;fill:#aaa;letter-spacing:2px}}.glint{{animation:a 6s ease-in-out infinite alternate}}@keyframes a{{from{{transform:translateX(-100px)}}to{{transform:translateX({w}px)}}}}.pulse{{animation:b 3s ease-in-out infinite alternate}}@keyframes b{{to{{opacity:.28}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><rect width="100%" height="100%" rx="16" fill="#090909"/><path d="M0 1H{w}" stroke="#292929"/><path class="glint" d="M0 1h98" stroke="#aaa" stroke-width="2"/>{s}</svg>''')
def txt(x,y,t,z=24,c=''):
 return f'<text x="{x}" y="{y}" font-size="{z}" class="{c}">{escape(t)}</text>'
def motif(x,y,i):
 s=''
 for j in range(15):
  a=j*(4+i*.8)
  s+=f'<ellipse cx="{x}" cy="{y}" rx="{47-j*.75}" ry="{12+j*1.1}" fill="none" stroke="#eee" stroke-opacity="{.95-j*.045}" transform="rotate({a} {x} {y})"/>'
 return '<g class="pulse">'+s+'</g>'
gh='https://github.com/yashrane2007'
li='https://www.linkedin.com/in/yash-rane2007/'
def img(id,alt,url='',w='100%'):
 s=f'<img src="./assets/{id}.svg" width="{w}" alt="{escape(alt)}">'
 return f'<a href="{url}">{s}</a>' if url else s
out=['''<picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/still.png"><img src="./assets/mono.gif" width="100%" alt="Yash Rane — Software Developer"></picture>''']
buttons=[]
for id,title,url in [('github','GitHub',gh),('linkedin','LinkedIn',li),('repos','Repositories',gh+'?tab=repositories')]:
 save(id,300,80,txt(26,50,title,26)+txt(245,50,'↗',27,'sub'))
 buttons.append(img(id,title,url,'32.6%'))
out+=[' '.join(buttons)]
save('intro',960,182,txt(36,43,'ABOUT ME',16,'tag')+txt(36,93,'I study computer science in Pune and build tools for the browser.',28)+txt(36,139,'I like working on timelines, maps and interfaces for AI.',24,'sub'))
out+=[img('intro','I study computer science in Pune and build tools for the browser. I like working on timelines, maps and interfaces for AI.')]
def section(name):
 out.append('### '+name)
section('Technology')
stack=['JavaScript','TypeScript','Java','Python','C++','React','Node.js','CSS','Gemini API']
s=''
for i,n in enumerate(stack):
 x=34+i%3*310;y=63+i//3*99
 s+=f'<rect x="{x}" y="{y-35}" width="56" height="56" rx="14" fill="#191919" stroke="#444"/><circle class="pulse" cx="{x+54}" cy="{y-32}" r="3" fill="white" style="animation-delay:-{i*.4}s"/>'+txt(x+10,y,['JS','TS','Jv','Py','C+','⚛','N','{ }','✦'][i],23)+txt(x+75,y,n,25)
save('stack',960,302,s)
out.append(img('stack',', '.join(stack)))
section('GitHub activity')
save('activity',960,128,motif(82,65,1)+txt(165,58,'Contribution history',29)+txt(165,95,'View my calendar and recent work on GitHub ↗',22,'sub'))
out.append(img('activity','GitHub contribution history',gh+'#year-link-2026'))
section('Projects')
projects=[
('Y-Ai','AI CHAT','A browser chat interface for asking questions and following up in the same conversation.','https://y-ai-chat.vercel.app/'),
('Frameflow Studio','VIDEO','Arrange clips on a timeline, adjust colour and export a graded video using local media.','https://frameflow-studio-azure.vercel.app/'),
('Pagefold Studio','PDF  /  IN DEVELOPMENT','Reorder pages, annotate documents and add signatures directly in the browser.',''),
('MetroLens AI','URBAN MOBILITY','Plan journeys across Pune and discover places near metro stations.',gh+'/Metro-Lens-'),
('Levelport','GAMES','Browse a collection of games and play directly in the browser.',gh+'/levelport'),
('Prompt Pilot','AI TOOLS','Refine a prompt and route it to a model suited to the task.',''),
('Racing game','EXPERIMENT','Exploring gear changes and graphics settings in a browser racer.',''),
('Digital comics marketplace','PROTOTYPE','Exploring how readers and sellers can trade digital comics, manga and manhwa.',''),
('e-Māpan','LEGAL METROLOGY','Follow a measuring instrument from registration through inspection and certification.','https://emapan.vercel.app/'),
('Yukti','PUBLIC PROCUREMENT','Help government teams evaluate startup proposals and track pilots before procurement.','https://yukti-bice.vercel.app/')]
for i,(name,tag,desc,url) in enumerate(projects):
 if i==8:
  section('Smart India Hackathon 2026')
  out.append('I led Team Astra on two public-sector prototypes.')
 s=motif(91,103,i)+txt(175,43,tag,16,'tag')+txt(174,94,name,36)
 if url:s+=txt(888,58,'↗',32)
 for j,line in enumerate(textwrap.wrap(desc,58)):s+=txt(175,139+j*31,line,23,'sub')
 id='work-'+str(i)
 save(id,960,203,s)
 out.append(img(id,name+' — '+desc,url))
 if i==1:out.append('[Frameflow source ↗]('+gh+'/Frameflow)')
 if i==9:out.append('[Yukti source ↗]('+gh+'/SIH-2026)')
 if i==7:
  section('Currently')
  s=''
  for k,(a,b) in enumerate([('BUILDING','Browser-based editing tools'),('LEARNING','Algorithms and open-source development'),('GOAL','Google Summer of Code 2027'),('OPEN TO','Internships and collaborations')]):
   s+=txt(34,57+k*59,a,17,'tag')+txt(252,57+k*59,b,26)
  save('now',960,272,s)
  out.append(img('now','Building browser editors. Learning algorithms and open source. GSoC 2027 goal. Open to internships and collaborations.',li))
Path('README.md').write_text('\n\n'.join(out).replace('#year-link-2026','')+'\n')
