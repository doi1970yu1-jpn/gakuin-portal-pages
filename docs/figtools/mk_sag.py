import sys,math;sys.path.insert(0,'/tmp/fx')
from lib import *
P='/home/claude/gakuin-portal-pages/quiz/img/'
UP='#e8eefc';LO='#fbe7a1'
def U(x,y,r=15):
    return f'<g transform="translate({x},{y}) rotate({r}) translate(2,-86) scale(1,-1)"><path d="{SAG_R}" fill="#ebe4d6" stroke="{INK}" stroke-width="2"/><path d="{SAG_C}" fill="{UP}" stroke="{INK}" stroke-width="2"/></g>'
def L(x,y,r=-12):
    return f'<g transform="translate({x},{y}) rotate({r}) translate(2,86)"><path d="{SAG_R}" fill="#ebe4d6" stroke="{INK}" stroke-width="2"/><path d="{SAG_C}" fill="{LO}" stroke="{INK}" stroke-width="2"/></g>'
def pair(cx,oy,m):
    if m=='open': return L(cx+12,oy+22)+U(cx,oy-20)
    if m=='deep': return L(cx+14,oy-26)+U(cx,oy+30)
    if m=='cross': return U(cx+14,oy+16)+L(cx-10,oy-18)
    if m=='jet': return L(cx+14,oy-12)+U(cx-34,oy+8,30)
b=''
for i,(x,m) in enumerate(zip([110,235,360,485],['open','deep','cross','jet'])):
    b+=f'<g transform="translate({x},200) scale(0.8) translate({-x},-200)">'+pair(x,200,m)+'</g>'+num(x,372,'①②③④'[i],14)
b+=txt(70,56,'唇側 ←',12,'start')+txt(300,56,'青：上顎の歯　黄：下顎の歯',12,c='#5a5f75')
open(P+'z6/17.svg','w').write(svg(b,title='上下の前歯の関係（横から見た模式図、左が唇側）'))

# Z2-22 オーバーバイト・オーバージェット
ux,uy,lx,ly=262,226,306,184
b=L(lx,ly)+U(ux,uy)
b+=f'<line x1="{ux}" y1="{uy}" x2="390" y2="{uy}" stroke="{INK}" stroke-dasharray="4 4"/><line x1="{lx}" y1="{ly}" x2="390" y2="{ly}" stroke="{INK}" stroke-dasharray="4 4"/>'
b+=f'<line x1="380" y1="{ly+3}" x2="380" y2="{uy-3}" stroke="{RED}" stroke-width="2.5"/><polygon points="380,{ly} 375,{ly+9} 385,{ly+9}" fill="{RED}"/><polygon points="380,{uy} 375,{uy-9} 385,{uy-9}" fill="{RED}"/>'+txt(396,(ly+uy)/2,'A',18,'start',RED,True)
bx2=lx-9
b+=f'<line x1="{ux}" y1="{uy}" x2="{ux}" y2="{uy+46}" stroke="{INK}" stroke-dasharray="4 4"/><line x1="{bx2}" y1="{uy-8}" x2="{bx2}" y2="{uy+46}" stroke="{INK}" stroke-dasharray="4 4"/>'
b+=f'<line x1="{ux+3}" y1="{uy+38}" x2="{bx2-3}" y2="{uy+38}" stroke="{BLUE}" stroke-width="2.5"/><polygon points="{ux},{uy+38} {ux+9},{uy+33} {ux+9},{uy+43}" fill="{BLUE}"/><polygon points="{bx2},{uy+38} {bx2-9},{uy+33} {bx2-9},{uy+43}" fill="{BLUE}"/>'+txt((ux+bx2)/2,uy+58,'B',18,'middle',BLUE,True)
b+=txt(150,120,'上顎中切歯',13)+txt(430,330,'下顎中切歯',13)+txt(70,56,'唇側 ←',12,'start')
open(P+'z2/22.svg','w').write(svg(b,title='上下の中切歯の位置関係（横から見た図、左が唇側）'))
