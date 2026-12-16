import sys,math;sys.path.insert(0,'/tmp/fx')
from lib import *
P='/home/claude/gakuin-portal-pages/quiz/img/'
def arr(x1,y1,x2,y2,c=RED,w=3.5):
    a=math.atan2(y2-y1,x2-x1);L=13
    p1=(x2-L*math.cos(a-0.45),y2-L*math.sin(a-0.45));p2=(x2-L*math.cos(a+0.45),y2-L*math.sin(a+0.45))
    return f'<line x1="{x1}" y1="{y1}" x2="{x2-8*math.cos(a):.1f}" y2="{y2-8*math.sin(a):.1f}" stroke="{c}" stroke-width="{w}"/><polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{c}"/>'
b=mandible(foramen=False)
b+=arr(390,98,390,50)+num(362,62,'①',14)
b+=arr(472,114,424,114)+num(446,80,'②',14)
b+=arr(452,322,470,252)+num(500,262,'③',14)
b+=arr(116,342,104,388)+num(80,370,'④',14)
b+=txt(560,140,'下顎頭',12)+f'<line x1="540" y1="134" x2="506" y2="110" stroke="{INK}" stroke-width="1.2"/>'
b+=txt(60,60,'← 前',13,'start')
open(P+'z2/17.svg','w').write(svg(b,title='下顎骨を外側から見た図と、筋が引く方向（左が前）'))
b=mandible()
b+=lead(470,46,480,104)+num(470,46,'①',14)
b+=lead(360,46,390,92)+num(360,46,'②',14)
b+=lead(170,360,188,280)+num(170,370,'③',14)
b+=lead(530,350,470,326)+num(540,354,'④',14)
b+=txt(60,60,'← 前',13,'start')
open(P+'z2/25.svg','w').write(svg(b,title='下顎骨を外側から見た模式図（左が前）'))
# Z6-29 整復：親指を下顎臼歯部に置き、押す方向
b=mandible(foramen=False)
tx,ty=256,180
b+=f'<ellipse cx="{tx}" cy="{ty}" rx="30" ry="15" fill="{SKIN}" stroke="{INK}" stroke-width="2"/>'+txt(tx,ty,'親指',12)
b+=arr(tx,ty-16,tx,ty-90,BLUE)+num(tx-24,ty-80,'①',14)
b+=arr(tx-32,ty,tx-110,ty,BLUE)+num(tx-96,ty-24,'②',14)
b+=f'<path d="M{tx+10},{ty+16} L{tx+10},{ty+120} L{tx+90},{ty+120}" fill="none" stroke="{BLUE}" stroke-width="3.5"/>'+arr(tx+60,ty+120,tx+100,ty+120,BLUE)+num(tx+124,ty+120,'③',14)
b+=arr(tx+30,ty-8,tx+96,ty-66,BLUE)+num(tx+118,ty-74,'④',14)
b+=txt(60,60,'← 前',13,'start')
open(P+'z6/29.svg','w').write(svg(b,title='顎関節脱臼の整復で、親指で押す方向（左が前）'))
