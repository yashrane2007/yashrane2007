import numpy as np
from PIL import Image, ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import distance_transform_edt, gaussian_filter
from math import *
F='/usr/share/fonts/truetype/artifacts/'
def font(s,b=False,m=False):
 return ImageFont.truetype(F+('dm-mono/DMMono_400Regular' if m else 'inter/Inter_'+('700Bold' if b else '400Regular'))+'.ttf',s)
def text(d,x,y,t,s,c=240,b=False,m=False):
 d.text((x,y),t,font=font(s,b,m),fill=c,anchor='ls')
def save(seq,name):
 seq[0].save('assets/'+name+'.gif',save_all=True,append_images=seq[1:],duration=40,loop=0,disposal=1,optimize=True)
 seq[0].save('assets/'+name+'.png')
mask=Image.new('L',(460,380))
d=ImageDraw.Draw(mask)
for p in [[(12,34),(48,34),(64,78),(99,34),(137,34),(75,111),(65,156),(32,156),(44,105)],[(143,34),(187,34),(201,38),(211,48),(214,62),(209,82),(198,96),(178,105),(200,156),(161,156),(137,92),(165,92),(175,87),(181,76),(180,66),(173,61),(121,61)],[(115,70),(146,70),(122,156),(90,156)]]:
 d.polygon([(x*2,y*2) for x,y in p],fill=255)
a=np.asarray(mask)>0
dist=distance_transform_edt(a)
dy,dx=np.gradient(gaussian_filter(np.minimum(dist,16),3))
y,x=np.indices(a.shape,dtype='f')/190
u=x*.49+y*.97+dx*.25+dy*.29+.11*np.sin(x*4+y*3)
base=Image.new('L',(1120,208),10)
d=ImageDraw.Draw(base)
text(d,283,102,'Yash Rane',68,246,True)
text(d,286,153,'Software Developer',32,175)
rng=np.random.default_rng(3)
particles=rng.random((620,3))
def header(t):
 im=base.copy()
 f=2*pi*t
 r=u+.13*np.sin(f+x*2)+.045*np.cos(f*2+y*6)
 light=np.interp(r%1,[0,.06,.24,.32,.34,.49,.58,.74,.79,.84,.98,1],[162,236,116,60,29,107,255,181,45,86,151,162])
 light+=105*np.exp(-((x+.38*y-(t*4-1))/.11)**2)
 chrome=Image.fromarray(np.where(a,np.clip(light+np.maximum(0,4-dist)*25,0,255),10).astype('uint8'))
 im.paste(chrome.resize((230,190),Image.Resampling.LANCZOS),(24,9))
 d=ImageDraw.Draw(im)
 for i in range(67):
  v=i/66
  q=2*pi*v
  for j in range(3):
   h=104+(16+44*v)*sin(q*(1.12+.09*j)-f+j*.83)+17*cos(q*2+f+j)
   c=int(14+v**.75*(97+89*cos(q-f+j)**2))
   X=705+i*6
   d.line((X,h-3-j,X,h+3+j),fill=c,width=2)
 for b,g,k in particles:
  v=(b+t)%1
  h=104+(16+44*v)*sin(v*2*pi*1.21-f+.83)+17*cos(v*4*pi+f+1)+(g-.5)*115*k
  d.point((705+v*396,h),fill=int(10+150*v*(1-k)))
 return im
def strip(t):
 im=Image.new('L',(1120,112),10)
 d=ImageDraw.Draw(im)
 f=t*tau
 for i in range(1,4):d.line((280*i,20,280*i,92),fill=42)
 for j in range(47):
  u=j/46
  h=2+sin(pi*u)**2*(7+17*(.5+.5*sin(u*16-f*2))**2+12*(.5+.5*sin(u*38+f*3)))
  x=27+j*5
  d.line((x,56-h,x,56+h),width=3,fill=int(88+155*(1+sin(u*7-f))/2))
 for j in range(3):
  for i in range(-1,5):
   x=307+i*47+(j*19+47*t)%47
   y=22+j*24
   if x<533 and x+42>308:d.rounded_rectangle((max(307,x),y,min(x+42,534),y+19),3,fill=[54,97,147][j])
 x=420-94*cos(f)
 d.line((x,13,x,99),fill=251,width=3)
 d.polygon([(x-6,13),(x+6,13),(x,21)],fill=255)
 for i in range(7):
  q=i/7*tau+f
  x=700+53*cos(q);y=56+16*sin(q)
  d.polygon([(x-37,y-22),(x+23,y-22),(x+37,y+22),(x-23,y+22)],fill=16,outline=int(142+94*sin(q)),width=2)
 pts=[(862,80),(908,80),(954,34),(1011,34),(1057,80),(1096,80)]
 d.line(pts,fill=86,width=3)
 for x,y in pts:d.ellipse((x-5,y-5,x+5,y+5),fill=10,outline=185,width=2)
 for j in range(30):
  z=((t-j*.003)%1)*5;i=int(z);a=z-i
  x,y=[b*(1-a)+c*a for b,c in zip(pts[i],pts[i+1])]
  r=5-j/8
  d.ellipse((x-r,y-r,x+r,y+r),fill=255-j*6)
 return im
if __name__=='__main__':
 save([header(i/150) for i in range(150)],'signature')
 save([strip(i/150) for i in range(150)],'reel')
