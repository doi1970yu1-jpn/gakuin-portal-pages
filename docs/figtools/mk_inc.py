import sys,math;sys.path.insert(0,'/tmp/fx')
from lib import *
P='/home/claude/gakuin-portal-pages/quiz/img/'
X=[105,230,355,480]
# Z6-21 破折（唇側から）。上顎なので切縁が下：flip
def up_inc(x,y,cut=None,expose=False,rootline=False):
    g=f'<g transform="translate({x},{y}) scale(1,-1)">'
    g+=f'<path d="{INC_R}" fill="#f7e3a6" stroke="{INK}" stroke-width="2"/><path d="{INC_C}" fill="#fdfcf7" stroke="{INK}" stroke-width="2"/>'
    g+=f'<path d="{INC_PULP}" fill="{PULP}" opacity=".9"/>'
    if cut: g+=f'<path d="{cut}" fill="#fff" stroke="none"/><clipPath id="k{abs(hash(cut))%9999}"><path d="{cut}"/></clipPath><rect x="-40" y="-90" width="80" height="100" fill="#fff" clip-path="url(#k{abs(hash(cut))%9999})"/><path d="{INC_C}" fill="none" stroke="#9aa0b4" stroke-width="1.6" stroke-dasharray="4 4" clip-path="url(#k{abs(hash(cut))%9999})"/><path d="{cut}" fill="none" stroke="{INK}" stroke-width="2" clip-path="url(#cc)"/>'
    if expose: g+=f'<circle cx="6" cy="-50" r="7" fill="#e0443a" stroke="{INK}" stroke-width="1.5"/>'
    if rootline: g+=f'<path d="M-26,38 L-6,46 L8,40 L22,50" fill="none" stroke="#e0443a" stroke-width="3"/>'
    return g+'</g>'
b=''
cuts=[ "M18,-77 L33,-77 L33,-60 C28,-64 22,-70 18,-77 Z",
       "M8,-78 L34,-78 L34,-40 C26,-48 14,-62 8,-78 Z",
       "M-6,-78 L34,-78 L34,-26 C20,-34 2,-56 -6,-78 Z", None]
for i,x in enumerate(X):
    b+=up_inc(x,236,cuts[i],expose=(i==2),rootline=(i==3))
    if i==1: b+=f'<path d="M{x+14},{236+62} L{x+26},{236+50}" stroke="#d8b24a" stroke-width="5"/>'
    b+=num(x,370,'①②③④'[i],14)
b+=txt(300,48,'',1)+txt(560,62,'',1)
b+=f'<rect x="40" y="40" width="0" height="0"/>'
b+=txt(300,58,'白：エナメル質　黄：象牙質　赤：歯髄',12,c='#5a5f75')
b='<defs><clipPath id="cc"><path d="'+INC_C+'"/></clipPath></defs>'+b
open(P+'z6/21.svg','w').write(svg(b,title='上顎中切歯の破折（唇側から見た模式図）'))
# 歯肉つきの前歯（歯冠が上）。margin は歯肉辺縁の高さ（歯頸部からの上下）
def gum_tooth(x,y,crownfill='#fdfcf7',plaque=None,mode='n',uid=''):
    g=f'<g transform="translate({x},{y})">'
    g+=f'<path d="{INC_C}" fill="{crownfill}" stroke="{INK}" stroke-width="2"/>'
    if plaque:
        h,c,op=plaque
        g+=f'<clipPath id="pc{uid}"><path d="{INC_C}"/></clipPath><path d="M-40,-4 C-20,-14 20,-14 40,-4 L40,{-4-h} C20,{-14-h} -20,{-14-h} -40,{-4-h} Z" fill="{c}" opacity="{op}" clip-path="url(#pc{uid})"/>'
    gm=f'M-56,70 L-56,10 C-46,8 -36,6 -30,2 C-18,-10 18,-10 30,2 C36,6 46,8 56,10 L56,70 Z'
    if mode=='festoon':
        gm='M-56,70 L-56,10 C-46,8 -40,4 -34,-2 C-36,-14 -24,-20 -12,-18 C-4,-24 4,-24 12,-18 C24,-20 36,-14 34,-2 C40,4 46,8 56,10 L56,70 Z'
    if mode=='cleft':
        gm='M-56,70 L-56,10 C-46,8 -36,6 -30,2 C-18,-10 -6,-10 -3,-9 L0,22 L3,-9 C6,-10 18,-10 30,2 C36,6 46,8 56,10 L56,70 Z'
    g+=f'<path d="{gm}" fill="{GUM}" stroke="{INK}" stroke-width="2"/>'
    if mode=='festoon': g+=f'<path d="M-30,2 C-26,-6 -14,-12 0,-12 C14,-12 26,-6 30,2" fill="none" stroke="#d98a98" stroke-width="2"/>'
    return g+'</g>'
b=''
pl=[None,(9,'#f1e7b8',.95),(18,'#d9c35a',.9),(46,'#b99a30',.95)]
for i,x in enumerate(X):
    b+=f'<g transform="translate({x},230) scale(1.25) translate({-x},-230)">'+gum_tooth(x,230,plaque=pl[i],uid=str(i))+'</g>'+num(x,350,'①②③④'[i],14)
b+=txt(300,384,'①プラークなし　②探針でこすると付く薄い膜　③肉眼で見える　④多量に付く',12,c='#5a5f75')
open(P+'z7/25.svg','w').write(svg(b,title='歯頸部のプラークの付き方（唇側から見た模式図）'))
b='<g transform="translate(190,210) scale(1.6) translate(-190,-210)">'+gum_tooth(190,210,mode='festoon')+'</g><g transform="translate(410,210) scale(1.6) translate(-410,-210)">'+gum_tooth(410,210,mode='cleft')+'</g>'
b+=txt(190,350,'A',18,bold=True)+txt(410,350,'B',18,bold=True)
open(P+'z7/27.svg','w').write(svg(b,title='歯肉の形の変化（唇側から見た模式図）'))
# Z7-28 テトラサイクリン（上顎前歯、歯冠が下）
b=''
for i,(x,s_) in enumerate([(176,0.86),(262,1.12),(358,1.12),(444,0.86)]):
    bands=''.join(f'<path d="M-40,{yy} C-20,{yy-6} 20,{yy-6} 40,{yy} L40,{yy+9} C20,{yy+3} -20,{yy+3} -40,{yy+9} Z" fill="#a88a5a" opacity=".55"/>' for yy in (-66,-48,-30,-14))
    b+=f'<g transform="translate({x},118) scale({s_},-{s_*1.45})"><clipPath id="t{i}"><path d="{INC_C}"/></clipPath><path d="{INC_C}" fill="#efe6d2" stroke="{INK}" stroke-width="2"/><g clip-path="url(#t{i})">{bands}</g></g>'
gm='M120,60 L500,60 L500,150 '
for x,s_ in [(444,0.86),(358,1.12),(262,1.12),(176,0.86)]:
    w=30*s_;gm+=f'L{x+w+2},160 C{x+w*0.6},134 {x-w*0.6},134 {x-w-2},160 '
gm+='L120,150 Z'
b+=f'<path d="{gm}" fill="{GUM}" stroke="{INK}" stroke-width="2"/>'
b+=txt(300,310,'歯の内部から、横じまの帯のように変色している',12,c='#5a5f75')
open(P+'z7/28.svg','w').write(svg(b,title='上顎前歯の着色（唇側から見た模式図）'))
