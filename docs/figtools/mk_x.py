import sys,math;sys.path.insert(0,'/tmp/fx')
from lib import *
P='/home/claude/gakuin-portal-pages/quiz/img/'
def arr(x1,y1,x2,y2,c='#ffd25a',w=3.5):
    a=math.atan2(y2-y1,x2-x1);L=14
    p1=(x2-L*math.cos(a-0.45),y2-L*math.sin(a-0.45));p2=(x2-L*math.cos(a+0.45),y2-L*math.sin(a+0.45))
    return f'<line x1="{x1}" y1="{y1}" x2="{x2-8*math.cos(a):.1f}" y2="{y2-8*math.sin(a):.1f}" stroke="{c}" stroke-width="{w}"/><polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{c}"/>'
# Z3-27 歯根嚢胞
b=xframe(150,46,300,330,150)+trab(152,160,296,210)
b+=f'<ellipse cx="300" cy="306" rx="54" ry="44" fill="#2e323d" stroke="#e8e8e8" stroke-width="4"/>'
b+=socket('m',300,150,1.25)+tooth('m',300,150,1.25,mode='x')
b+=f'<path d="M300,86 C286,80 280,96 284,110 C290,128 306,130 312,116 C318,100 314,84 300,86 Z" fill="#2e323d"/>'  # 深いう蝕
b+=arr(420,340,352,316)
b+=txt(300,390,'白：不透過（エナメル質・骨など）　黒：透過',12,c='#5a5f75')
open(P+'z3/27.svg','w').write(svg(b,title='下顎大臼歯のエックス線写真（模式図）'))
# Z6-30 歯根膜腔の拡大
b=xframe(170,46,260,330,140)+trab(172,150,256,220,seed=5)
b+=socket('p',300,140,1.35,pdl=9,ld=2.5,pdlc='#262a34')+tooth('p',300,140,1.35,mode='x')
b+=arr(410,250,352,226)
b+=txt(300,390,'白：不透過　黒：透過',12,c='#5a5f75')
open(P+'z6/30.svg','w').write(svg(b,title='下顎小臼歯のエックス線写真（模式図）'))
# Z2-26 歯槽硬線
b=xframe(170,46,260,330,140)+trab(172,150,256,220,seed=7,n=40)
b+=socket('p',300,140,1.35,pdl=6,ld=5)+tooth('p',300,140,1.35,mode='x')
b+=lead(120,90,300,82)+num(110,90,'①',14)
b+=lead(470,236,331,236,'#ffd25a')+num(484,230,'②',14)     # 歯根膜腔（黒い細い線）
b+=lead(470,184,345,190,'#ffd25a')+num(484,180,'③',14)     # 歯槽硬線（白い細い線）
b+=lead(120,240,300,240)+num(110,240,'④',14)               # 根管
open(P+'z2/26.svg','w').write(svg(b,title='下顎小臼歯のエックス線写真（模式図）'))
# Z9-18 咬翼法
b=f'<rect x="90" y="56" width="420" height="300" rx="14" fill="{XSOFT}"/>'
b+=f'<path d="M90,108 L510,108 L510,70 Q510,56 496,56 L104,56 Q90,56 90,70 Z" fill="{XBONE}"/>'+f'<path d="M90,304 L510,304 L510,342 Q510,356 496,356 L104,356 Q90,356 90,342 Z" fill="{XBONE}"/>'
xs=[(150,'p'),(220,'p'),(310,'m'),(420,'m')]
for x,k in xs:
    sc=0.95 if k=='m' else 1.0
    b+=f'<g clip-path="url(#cu)">'+tooth(k,x,128,sc,flip=True,mode='x')+'</g>'
    b+=f'<g clip-path="url(#cl)">'+tooth(k,x,284,sc,mode='x')+'</g>'
defs='<defs><clipPath id="cu"><rect x="90" y="56" width="420" height="150"/></clipPath><clipPath id="cl"><rect x="90" y="206" width="420" height="150"/></clipPath></defs>'
b=defs+b+f'<line x1="90" y1="206" x2="510" y2="206" stroke="#666" stroke-dasharray="6 5"/>'
b+=txt(300,380,'上下の歯の歯冠と歯槽骨頂が1枚に写っている',12,c='#5a5f75')
open(P+'z9/18.svg','w').write(svg(b,title='口内法エックス線写真（模式図）'))
# Z3-26 エナメル上皮腫（下顎のパノラマの一部）
b=f'<rect x="60" y="50" width="480" height="300" rx="14" fill="{XSOFT}"/>'
b+=f'<path d="M60,150 C200,132 400,132 540,150 L540,336 Q540,350 526,350 L74,350 Q60,350 60,336 Z" fill="{XBONE}"/>'+trab(62,150,476,196,n=50,seed=9)
b+=socket('p',130,150,1.05)+tooth('p',130,150,1.05,mode='x')
for cx,cy,rx,ry in [(300,230,58,50),(372,250,44,40),(250,272,40,34),(330,296,46,34),(410,300,34,30),(220,226,30,30)]:
    b+=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#30343f" stroke="#cfd2d8" stroke-width="3"/>'
# 隣の歯（根が斜めに吸収されている）
b+=f'<g clip-path="url(#rr)">'+socket('m',214,150,1.1)+tooth('m',214,150,1.1,mode='x')+'</g>'
b='<defs><clipPath id="rr"><path d="M60,40 L320,40 L320,160 L262,160 L200,240 L150,240 L150,40 Z"/></clipPath></defs>'+b
b+=txt(300,376,'大小の透過像が仕切りをもって集まっている（多房性）',12,c='#5a5f75')
open(P+'z3/26.svg','w').write(svg(b,title='下顎のパノラマエックス線写真の一部（模式図）'))
