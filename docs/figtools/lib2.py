# 図の問題を足すための共通部品（lib.py に追加）
import math,json,os
from lib import *
import lib as _lib
def num(x,y,t,r=16): return _lib.num(x,y,t,r)
SOFT=['#e8eefc','#d9f0e3','#fbe7a1','#f3d9d0','#ece4f7','#dff3f7','#fde2cf']
HL='#fff3b0'   # 「ア」のところ
def esc(s): return str(s).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def T(x,y,s,size=14,anchor='middle',c=INK,bold=False,lh=None):
    """改行（\\n）のある文字。y は全体のまん中"""
    ls=str(s).split('\n'); lh=lh or size*1.3; y0=y-(len(ls)-1)*lh/2
    b=' font-weight="bold"' if bold else ''
    return ''.join(f'<text x="{x}" y="{y0+i*lh:.1f}" dy="0.35em" text-anchor="{anchor}" font-size="{size}" fill="{c}"{b}>{esc(l)}</text>' for i,l in enumerate(ls))
def arrow(x1,y1,x2,y2,c=INK,w=2.2,hd=10,dash=None):
    a=math.atan2(y2-y1,x2-x1); bx,by=x2-hd*math.cos(a),y2-hd*math.sin(a)
    p1=(bx+hd*.5*math.sin(a),by-hd*.5*math.cos(a)); p2=(bx-hd*.5*math.sin(a),by+hd*.5*math.cos(a))
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{c}" stroke-width="{w}"{d}/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{c}"/>')
def mark(x,y,t,r=14):
    """番号・記号。①〜④は丸、ア・A などは四角"""
    if t in '①②③④⑤⑥': return num(x,y,t,r)
    return f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" rx="5" fill="{RED}"/>'+T(x,y,t,r*1.15,c='#fff',bold=True)
def box(x,y,w,h,label='',fill=SOFT[0],size=15,rx=10,stroke=INK,bold=False):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
    if label in ('①','②','③','④','ア','イ','A','B','C','D'):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{HL if label=="ア" else "#fff"}" stroke="{stroke}" stroke-width="2" stroke-dasharray="{"" if label!="ア" else "6 4"}"/>'+mark(x+w/2,y+h/2,label)
    return s+(T(x+w/2,y+h/2,label,size,bold=bold) if label else '')
def flow(labels,x=30,y=170,w=None,h=64,gap=26,vertical=False,fills=None,size=14):
    n=len(labels); out=''
    if vertical:
        W=w or 260; H=h
        for i,l in enumerate(labels):
            yy=y+i*(H+gap); out+=box(x,yy,W,H,l,(fills or SOFT)[i%7],size)
            if i<n-1: out+=arrow(x+W/2,yy+H+2,x+W/2,yy+H+gap-2)
        return out
    W=w or (540-(n-1)*gap)/n
    for i,l in enumerate(labels):
        xx=x+i*(W+gap); out+=box(xx,y,W,h,l,(fills or SOFT)[i%7],size)
        if i<n-1: out+=arrow(xx+W+2,y+h/2,xx+W+gap-2,y+h/2)
    return out
def table(x,y,colw,rows,rh=40,size=14,head=True):
    out='';yy=y
    for r,row in enumerate(rows):
        xx=x; h=rh*max(str(c).count('\n')+1 for c in row)**.8
        for c,cell in enumerate(row):
            cell=str(cell); f='#e8eefc' if (head and r==0) or c==0 else '#fff'
            if cell=='ア': f=HL
            out+=f'<rect x="{xx}" y="{yy:.1f}" width="{colw[c]}" height="{h:.1f}" fill="{f}" stroke="{INK}" stroke-width="1.5"/>'
            out+=(mark(xx+colw[c]/2,yy+h/2,'ア',12) if cell=='ア' else T(xx+colw[c]/2,yy+h/2,cell,size,bold=(head and r==0)))
            xx+=colw[c]
        yy+=h
    return out
class Ax:
    """グラフの軸。data の座標を画面の座標に直す"""
    def __init__(s,x0,y0,w,h,xr,yr,xl='',yl='',xt=(),yt=(),grid=True):
        s.x0,s.y0,s.w,s.h,s.xr,s.yr=x0,y0,w,h,xr,yr
        o=f'<line x1="{x0}" y1="{y0}" x2="{x0+w}" y2="{y0}" stroke="{INK}" stroke-width="2"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-h}" stroke="{INK}" stroke-width="2"/>'
        for v in xt:
            X=s.X(v if not isinstance(v,tuple) else v[0]); lab=v if not isinstance(v,tuple) else v[1]
            o+=f'<line x1="{X}" y1="{y0}" x2="{X}" y2="{y0+5}" stroke="{INK}" stroke-width="1.5"/>'+T(X,y0+17,lab,12)
        for v in yt:
            Y=s.Y(v if not isinstance(v,tuple) else v[0]); lab=v if not isinstance(v,tuple) else v[1]
            if grid: o+=f'<line x1="{x0}" y1="{Y}" x2="{x0+w}" y2="{Y}" stroke="#d6dae6" stroke-width="1"/>'
            o+=f'<line x1="{x0-5}" y1="{Y}" x2="{x0}" y2="{Y}" stroke="{INK}" stroke-width="1.5"/>'+T(x0-9,Y,lab,12,'end')
        o+=T(x0+w/2,y0+38,xl,13)+(f'<text x="{x0-44}" y="{y0-h/2}" text-anchor="middle" font-size="13" fill="{INK}" transform="rotate(-90 {x0-44} {y0-h/2})">{esc(yl)}</text>' if yl else '')
        s.svg=o
    def X(s,v): return round(s.x0+(v-s.xr[0])/(s.xr[1]-s.xr[0])*s.w,1)
    def Y(s,v): return round(s.y0-(v-s.yr[0])/(s.yr[1]-s.yr[0])*s.h,1)
    def line(s,pts,c=BLUE,w=3,dash=None,smooth=True):
        P=[(s.X(a),s.Y(b)) for a,b in pts]
        d=' stroke-dasharray="%s"'%dash if dash else ''
        if smooth and len(P)>2:
            path=f'M{P[0][0]},{P[0][1]}'
            for i in range(1,len(P)):
                p0=P[i-2] if i>1 else P[i-1]; p1=P[i-1]; p2=P[i]; p3=P[i+1] if i+1<len(P) else P[i]
                c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
                path+=f' C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]},{p2[1]}'
            return f'<path d="{path}" fill="none" stroke="{c}" stroke-width="{w}"{d}/>'
        return f'<polyline points="{" ".join(f"{a},{b}" for a,b in P)}" fill="none" stroke="{c}" stroke-width="{w}"{d}/>'
    def bar(s,xv,yv,bw,c=BLUE): 
        X=s.X(xv);Y=s.Y(yv); return f'<rect x="{X-bw/2}" y="{Y}" width="{bw}" height="{s.y0-Y}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
def pie(cx,cy,r,parts,labels=True,size=13):
    """parts=[(値,色,ラベル)]"""
    tot=sum(p[0] for p in parts); a=-math.pi/2; o=''
    for v,c,l in parts:
        b=a+2*math.pi*v/tot; big=1 if b-a>math.pi else 0
        o+=f'<path d="M{cx},{cy} L{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f} A{r},{r} 0 {big} 1 {cx+r*math.cos(b):.1f},{cy+r*math.sin(b):.1f} Z" fill="{c}" stroke="#fff" stroke-width="2"/>'
        m=(a+b)/2
        if labels and l: o+=(mark(cx+r*.62*math.cos(m),cy+r*.62*math.sin(m),l,13) if l in '①②③④アイ' else T(cx+r*.62*math.cos(m),cy+r*.62*math.sin(m),l,size))
        a=b
    return o
def cycle(labels,cx=300,cy=210,R=140,bw=150,bh=52,size=14):
    n=len(labels); o=''; pts=[]
    for i in range(n):
        a=-math.pi/2+2*math.pi*i/n; pts.append((cx+R*math.cos(a)*1.25,cy+R*math.sin(a)))
    for i in range(n):
        a1=-math.pi/2+2*math.pi*(i+.5)/n; a0=a1-0.32; a2=a1+0.32
        o+=arrow(cx+R*.92*math.cos(a0)*1.25,cy+R*.92*math.sin(a0),cx+R*.92*math.cos(a2)*1.25,cy+R*.92*math.sin(a2),c='#8a93ad',w=2.4)
    for (x,y),l in zip(pts,labels): o+=box(x-bw/2,y-bh/2,bw,bh,l,SOFT[labels.index(l)%7],size)
    return o
QS=[]
def Q(id,q,c,a,e,w,body,alt,f,h=400,title=None,mk=None,cr='学院作成（試作）'):
    g=id.split('-')[0].lower(); n=id.split('-')[1]
    os.makedirs(f'out/img/{g}',exist_ok=True)
    open(f'out/img/{g}/{n}.svg','w').write(svg(body,600,h,title))
    d=dict(id=id,f=f,q=q,c=c,a=a if isinstance(a,list) else [a],e=e,img=f'img/{g}/{n}.svg',cr=cr,alt=alt,w=w)
    if mk: d['mk']=mk
    QS.append(d)
def save(name):
    os.makedirs('out',exist_ok=True); json.dump(QS,open(f'out/{name}.json','w'),ensure_ascii=False,indent=0)
    print(name,len(QS))
