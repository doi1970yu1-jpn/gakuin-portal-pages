import sys,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib2 import *
import lib2
def lab(x,y,s,size=14,anchor='middle',c=INK,bold=False): return T(x,y,s,size,anchor,c,bold)
def P(t,id,q,c,a,e,w,body,alt,f,h=400,title=None):
    lib2.Q(id,q,c,a,e,w,body,alt,f,h,title); d=lib2.QS[-1]; d['t']=[t]; d['y']=1
    if c[0].startswith('①') and c[-1].startswith('④'): d['fix']=True
def X(t,id,q,c,a,e,w,f): lib2.QS.append(dict(id=id,f=f,q=q,c=c,a=a if isinstance(a,list) else [a],e=e,w=w,y=1,t=[t]))
def PH(t,id,q,c,a,e,w,img,mk,alt,f): lib2.QS.append(dict(id=id,f=f,q=q,c=c,a=a if isinstance(a,list) else [a],e=e,w=w,img=img,mk=mk,alt=alt,cr='使用許諾済',y=1,t=[t]))
def path(d,fill='none',c=INK,w=2,extra=''): return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" {extra}/>'
def circ(x,y,r,fill='#fff',c=INK,w=2,extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}" {extra}/>'
def ell(x,y,rx,ry,fill='#fff',c=INK,w=2,extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{c}" stroke-width="{w}" {extra}/>'
def L(x1,y1,x2,y2,c=INK,w=2,dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
N4=['①','②','③','④']
