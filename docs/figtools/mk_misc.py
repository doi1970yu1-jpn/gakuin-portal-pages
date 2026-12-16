import sys,math;sys.path.insert(0,'/tmp/fx')
from lib import *
P='/home/claude/gakuin-portal-pages/quiz/img/'
# Z2-08 側頭筋の停止（新しい下顎骨で）
b=mandible()
b+=lead(330,50,390,92)+num(330,46,'①',14)
b+=lead(556,64,494,100)+num(560,60,'②',14)
b+=lead(556,360,470,326)+num(560,360,'③',14)
b+=lead(110,380,188,278)+num(100,382,'④',14)
b+=txt(60,60,'← 前',13,'start')
open(P+'z2/08.svg','w').write(svg(b,title='下顎骨を外側から見た模式図（左が前）'))
# Z2-16 顎関節の矢状断
b=f'<path d="M40,60 L560,60 L560,150 C520,150 500,140 470,150 C440,160 420,190 400,198 C380,204 350,186 330,150 C310,110 260,96 220,110 C180,124 168,170 140,190 C120,204 80,200 40,196 Z" fill="{BONE}" stroke="{INK}" stroke-width="2.2"/>'
b+=f'<ellipse cx="470" cy="210" rx="28" ry="22" fill="#fff" stroke="{INK}" stroke-width="2"/>'+txt(470,250,'外耳道',12)
b+=f'<path d="M204,160 C224,132 264,124 296,134 C314,140 324,152 326,168 C306,162 274,160 250,166 C232,170 216,176 206,180 C198,174 198,166 204,160 Z" fill="#b9d4f5" stroke="{INK}" stroke-width="2"/>'
b+=f'<path transform="translate(0,-9)" d="M226,400 L238,262 C224,238 224,206 242,190 C262,172 300,170 318,190 C332,206 330,236 316,256 L318,384 Z" fill="#f7e3a6" stroke="{INK}" stroke-width="2.2"/>'
b+=lead(110,250,140,190)+num(100,262,'①',14)
b+=lead(300,46,262,112)+num(300,42,'②',13)
b+=lead(380,120,300,140)+num(392,114,'③',14)
b+=lead(390,300,312,262)+num(402,306,'④',14)
b+=txt(60,330,'← 前',13,'start')
open(P+'z2/16.svg','w').write(svg(b,title='顎関節の矢状断（模式図、左が前）'))
# Z2-23 スピーの彎曲（歯列を横から、左が前）
def cy(x): return 215-0.0009*(x-310)**2
def ang(x): return math.degrees(math.atan(-2*0.0009*(x-310)))
teeth=[(110,'i',0.55),(146,'i',0.55),(186,'c',0.6),(228,'p',0.62),(270,'p',0.62),(326,'m',0.62),(396,'m',0.6),(460,'m',0.56)]
b=''
for x,k,s_ in teeth:
    y=cy(x);a=ang(x)
    if k in('i','c'):
        crown=INC_C if k=='i' else PM_CROWN; root=INC_R if k=='i' else PM_ROOT
    else:
        crown={'p':PM_CROWN,'m':MOL_CROWN}[k];root={'p':PM_ROOT,'m':MOL_ROOT}[k]
    # 下顎（歯冠が上）
    b+=f'<g transform="translate({x},{y+74*s_}) rotate({a}) scale({s_})"><path d="{root}" fill="#f7e3a6" stroke="{INK}" stroke-width="3"/><path d="{crown}" fill="#fbe7a1" stroke="{INK}" stroke-width="3"/></g>'
    # 上顎（歯冠が下）
    b+=f'<g transform="translate({x+8},{y-74*s_}) rotate({a}) scale({s_},-{s_})"><path d="{root}" fill="#f7e3a6" stroke="{INK}" stroke-width="3"/><path d="{crown}" fill="#e8eefc" stroke="{INK}" stroke-width="3"/></g>'
pts=' '.join(f'{x},{cy(x):.1f}' for x in range(80,500,10))
b+=f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="8 5"/>'
b+=txt(60,60,'← 前',13,'start')+txt(300,378,'青：上顎の歯　黄：下顎の歯　破線：かみ合わせの線',12,c='#5a5f75')
open(P+'z2/23.svg','w').write(svg(b,title='歯列を横から見た模式図（左が前）'))
