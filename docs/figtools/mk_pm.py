import sys,math;sys.path.insert(0,'/tmp/fx')
from lib import *
P='/home/claude/gakuin-portal-pages/quiz/img/'
def arr(x1,y1,x2,y2,c=RED,w=3):
    a=math.atan2(y2-y1,x2-x1);L=12
    p1=(x2-L*math.cos(a-0.45),y2-L*math.sin(a-0.45));p2=(x2-L*math.cos(a+0.45),y2-L*math.sin(a+0.45))
    return f'<line x1="{x1}" y1="{y1}" x2="{x2-7*math.cos(a):.1f}" y2="{y2-7*math.sin(a):.1f}" stroke="{c}" stroke-width="{w}"/><polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{c}"/>'
def bone(x1,x2,y,h,c=BONE): return f'<rect x="{x1}" y="{y}" width="{x2-x1}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
def gum(x1,x2,y,c=GUM,th=24):
    return f'<path d="M{x1},{y} L{x2},{y} L{x2},{y+th} L{x1},{y+th} Z" fill="{c}" stroke="none"/><line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{INK}" stroke-width="2"/>'
# ---- Z6-18 外傷 ----
b=''
for i,x in enumerate([105,230,355,480]):
    dy={0:0,1:34,2:-34,3:None}[i]
    b+=bone(x-55,x+55,200,150)+gum(x-55,x+55,186,th=30)
    orig=f'<g transform="translate({x},196)"><path d="{INC_C} {INC_R}" fill="none" stroke="#8a90a6" stroke-width="1.6" stroke-dasharray="5 4"/></g>'
    if i==3:
        b+=f'<g transform="translate({x},196)"><path d="{INC_R}" fill="#fff" stroke="none"/></g>'+orig
        b+=f'<g transform="translate({x+18},126) rotate(28) scale(0.8)">'+f'<path d="{INC_R}" fill="#f7e3a6" stroke="{INK}" stroke-width="2.5"/><path d="{INC_C}" fill="#fdfcf7" stroke="{INK}" stroke-width="2.5"/></g>'
    else:
        if i==2: b+=f'<g transform="translate({x},196)"><path d="{INC_R}" fill="#fff" stroke="none"/></g>'
        b+=incisor(x,196+dy)+(orig if dy else '')
    b+=num(x,372,'①②③④'[i],14)
open(P+'z6/18.svg','w').write(svg(b,title='歯の外傷（模式図、破線は外傷を受ける前の歯の位置）'))
# ---- Z7-29 根面う蝕の起こりやすい部位 ----
x,y=300,170
b=bone(150,450,250,130)+tooth('p',x,y,1.3)
b+=f'<path d="M150,236 L246,236 C254,236 258,240 260,250 L340,250 C342,240 346,236 354,236 L450,236 L450,262 L150,262 Z" fill="{GUM}" stroke="{INK}" stroke-width="2"/>'
b=bone(150,450,262,118)+f'<path d="M150,236 L450,236 L450,264 L150,264 Z" fill="{GUM}" stroke="{INK}" stroke-width="2"/>'+tooth('p',x,y,1.3)
b+=f'<line x1="250" y1="{y}" x2="350" y2="{y}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="5 4"/>'+txt(470,y,'セメント-エナメル境',12,'start',RED)+f'<line x1="352" y1="{y}" x2="466" y2="{y}" stroke="{RED}" stroke-width="1" opacity=".5"/>'
b+=lead(120,90,300,76)+num(108,90,'①',14)
b+=lead(120,150,262,158)+num(108,150,'②',14)
b+=lead(120,210,265,208)+num(108,210,'③',14)
b+=lead(120,300,276,292)+num(108,300,'④',14)
open(P+'z7/29.svg','w').write(svg(b,title='歯肉が退縮した高齢者の下顎小臼歯（模式図）'))
# ---- Z7-30 ラバーカップ ----
x,y=300,190
b=bone(160,440,268,112)+f'<path d="M160,248 L440,248 L440,270 L160,270 Z" fill="{GUM}" stroke="{INK}" stroke-width="2"/>'+tooth('p',x,y,1.3)
b+=f'<path d="M262,206 C250,210 236,214 226,218 L226,246 C236,250 250,256 260,262 C264,248 266,222 262,206 Z" fill="#9ad06a" stroke="{INK}" stroke-width="2"/>'
b+=f'<path d="M226,222 L196,226 L196,240 L226,244 Z" fill="#9ad06a" stroke="{INK}" stroke-width="2"/><rect x="100" y="226" width="98" height="14" rx="6" fill="#9aa0b4" stroke="{INK}" stroke-width="2"/>'
b+=arr(170,320,256,264,BLUE)+txt(166,330,'カップの縁が',12,'end')+txt(166,346,'歯肉縁にわずかに入る',12,'end')
open(P+'z7/30.svg','w').write(svg(b,title='ラバーカップで歯面研磨をする様子（横から見た模式図）'))
# ---- Z3-30 中心結節 ----
b=''
# 咬合面（左）
b+=f'<path d="M110,200 C110,150 150,126 190,126 C232,126 266,150 266,196 C266,244 232,268 190,268 C146,268 110,246 110,200 Z" fill="#fdfcf7" stroke="{INK}" stroke-width="2.2"/>'
b+=f'<path d="M136,196 C160,186 176,190 190,196 C206,190 222,186 244,196" fill="none" stroke="{INK}" stroke-width="1.6"/>'
b+=f'<path d="M190,150 L190,180 M190,212 L190,244" stroke="{INK}" stroke-width="1" opacity=".4"/>'
b+=f'<circle cx="190" cy="196" r="9" fill="#f4e6b8" stroke="{INK}" stroke-width="1.8"/>'
b+=arr(150,320,186,206)+txt(188,104,'咬合面から',13)+txt(110,126,'頬側',11,'end')
# 頬側から（右）：歯冠の中央に小さな突起
b+=f'<g transform="translate(420,196) scale(1.05)"><path d="{PM_ROOT}" fill="#f7e3a6" stroke="{INK}" stroke-width="1.6"/><path d="{PM_CROWN}" fill="#fdfcf7" stroke="{INK}" stroke-width="1.6"/><path d="M-6,-75 C-6,-86 6,-86 6,-75 Z" fill="#f4e6b8" stroke="{INK}" stroke-width="1.4"/></g>'
b+=arr(500,82,430,112)+txt(420,80,'',1)+txt(420,104-10,'',1)+txt(420,372,'頬側から',13)
open(P+'z3/30.svg','w').write(svg(b,title='下顎第二小臼歯（模式図）'))
# ---- Z6-19 エーカースクラスプ ----
x,y=300,262
b=f'<path d="M150,{y} L450,{y} L450,380 L150,380 Z" fill="{GUM}" stroke="{INK}" stroke-width="2"/>'
b+=f'<g transform="translate({x},{y}) scale(1.9)"><path d="{PM_CROWN}" fill="#fdfcf7" stroke="{INK}" stroke-width="1.05"/></g>'
b+=f'<path d="M236,214 C262,200 338,200 364,214" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 5"/>'+txt(470,196,'サベイライン',12,'start',BLUE)+f'<line x1="368" y1="210" x2="466" y2="198" stroke="{BLUE}" stroke-width="1" opacity=".6"/>'
b+=f'<path d="M236,134 C252,122 276,118 298,122" fill="none" stroke="#8a8f9e" stroke-width="12"/>'
b+=f'<path d="M188,246 C198,200 214,160 236,134" fill="none" stroke="#8a8f9e" stroke-width="12"/>'
b+=f'<path d="M226,176 C250,180 278,190 304,204" fill="none" stroke="#8a8f9e" stroke-width="11"/>'
b+=f'<path d="M304,204 C326,216 346,226 362,232" fill="none" stroke="#8a8f9e" stroke-width="6"/>'
b+=f'<rect x="60" y="236" width="132" height="40" rx="8" fill="#f3a9b5" stroke="{INK}" stroke-width="2"/>'+txt(126,256,'義歯床',12)
b+=lead(268,62,268,120)+num(268,56,'①',14)
b+=lead(150,150,244,180)+num(136,148,'②',14)
b+=lead(440,290,358,232)+num(454,296,'③',14)
b+=lead(140,206,202,206)+num(126,204,'④',14)
open(P+'z6/19.svg','w').write(svg(b,title='鉤歯（小臼歯）とエーカースクラスプ（頬側から見た模式図）'))
# ---- Z2-14 歯根膜の主線維（歯根と歯槽骨の縦断） ----
x,y=300,110
b=f'<path d="M150,140 L240,140 C246,140 250,146 252,154 L262,360 L150,360 Z" fill="{BONE}" stroke="{INK}" stroke-width="2"/>'
b+=f'<path d="M450,140 L360,140 C354,140 350,146 348,154 L338,360 L450,360 Z" fill="{BONE}" stroke="{INK}" stroke-width="2"/>'
b+=f'<path d="M150,360 L450,360 L450,384 L150,384 Z" fill="{BONE}" stroke="{INK}" stroke-width="2"/>'
b+=f'<path d="M272,110 L328,110 L334,330 C330,352 316,362 300,362 C284,362 270,352 266,330 Z" fill="#f7e3a6" stroke="{INK}" stroke-width="2"/>'+txt(300,240,'歯根',13)
for s_ in (-1,1):
    xr=300+s_*30; xb=300+s_*48
    b+=f'<path d="M{300+s_*29},{120} L{300+s_*56},{148}" stroke="{BLUE}" stroke-width="2.6"/>'   # 歯槽頂線維（歯頸部→歯槽頂）
    b+=f'<path d="M{300+s_*32},166 L{300+s_*52},166" stroke="{BLUE}" stroke-width="2.6"/>'  # 水平
    for yy in (206,236,266,296): b+=f'<path d="M{300+s_*34},{yy+22} L{300+s_*52},{yy}" stroke="{BLUE}" stroke-width="2.6"/>'  # 斜走
for a in (-40,-15,15,40):
    import math as m
    b+=f'<line x1="{300+16*m.sin(m.radians(a)):.1f}" y1="{356+6*m.cos(m.radians(a)):.1f}" x2="{300+34*m.sin(m.radians(a)):.1f}" y2="{368+8*m.cos(m.radians(a)):.1f}" stroke="{BLUE}" stroke-width="2.6"/>'
b+=txt(196,250,'歯槽骨',13)
b+=lead(110,120,258,134)+num(98,120,'①',14)
b+=lead(110,166,268,166)+num(98,166,'②',14)
b+=lead(110,224,262,220)+num(98,224,'③',14)
b+=lead(490,372,312,370)+num(504,372,'④',14)
open(P+'z2/14.svg','w').write(svg(b,title='歯根膜の主線維（縦断面の模式図）'))
# ---- Z6-15 根分岐部病変 3度 ----
x,y=300,176
b=f'<path d="M120,226 L216,226 C232,228 244,236 250,250 L250,384 L120,384 Z M480,226 L384,226 C368,228 356,236 350,250 L350,384 L480,384 Z" fill="{BONE}" stroke="{INK}" stroke-width="2"/>'
b+=f'<path d="M120,344 C220,340 270,336 300,336 C330,336 380,340 480,344 L480,384 L120,384 Z" fill="{BONE}" stroke="{INK}" stroke-width="2"/>'
b+=f'<line x1="560" y1="270" x2="318" y2="270" stroke="#7d8394" stroke-width="6"/><line x1="318" y1="270" x2="286" y2="272" stroke="#7d8394" stroke-width="4"/><circle cx="286" cy="272" r="4" fill="#7d8394"/>'
b+=tooth('m',x,y,1.3)
b+=f'<rect x="508" y="262" width="52" height="16" rx="4" fill="#5b6070"/>'
b+=txt(560,300,'プローブ',12,'end')
b+=txt(40,62,'根分岐部の骨がなくなり、頬側から入れた',12,'start')+txt(40,80,'プローブの先が舌側まで通り抜けている',12,'start')
open(P+'z6/15.svg','w').write(svg(b,title='下顎大臼歯の根分岐部（頬側から見た模式図）'))
