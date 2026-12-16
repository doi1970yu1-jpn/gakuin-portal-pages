import sys,math;sys.path.insert(0,'/tmp/fx')
from lib import *
P='/home/claude/gakuin-portal-pages/quiz/img/'
CART='#dfeee3'
# Z1-19 気管と気管支（前から。図の左＝体の右）
b=f'<path d="M150,150 C110,190 100,300 120,360 C170,372 230,360 256,330 L262,190 C240,150 190,130 150,150 Z" fill="#fbe3e6" stroke="#e7b9c0" stroke-width="2"/>'
b+=f'<path d="M450,150 C490,190 500,300 480,360 C430,372 370,360 344,330 L338,196 C360,150 410,130 450,150 Z" fill="#fbe3e6" stroke="#e7b9c0" stroke-width="2"/>'
b+=f'<path d="M278,56 L322,56 L330,78 L326,104 L274,104 L270,78 Z" fill="#cfe0f3" stroke="{INK}" stroke-width="2"/>'  # 喉頭
b+=f'<path d="M282,104 L318,104 L318,206 L282,206 Z" fill="{CART}" stroke="{INK}" stroke-width="2"/>'
for yy in range(114,206,12): b+=f'<line x1="283" y1="{yy}" x2="317" y2="{yy}" stroke="#9fbfa8" stroke-width="3"/>'
# 右主気管支（図の左）：太く短く急
b+=f'<path d="M284,204 L246,276 L270,286 L300,216 Z" fill="{CART}" stroke="{INK}" stroke-width="2"/>'
# 左主気管支（図の右）：細く長く水平に近い
b+=f'<path d="M316,204 L392,250 L382,266 L302,222 Z" fill="{CART}" stroke="{INK}" stroke-width="2"/>'
b+=f'<path d="M250,282 L214,320 M262,286 L258,336 M388,262 L420,300 M390,256 L432,262" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
b+=f'<path d="M250,282 L214,320 M262,286 L258,336 M388,262 L420,300 M390,256 L432,262" stroke="{CART}" stroke-width="5" stroke-linecap="round"/>'
b+=lead(470,80,326,80)+num(484,80,'④',14)
b+=lead(470,150,318,150)+num(484,150,'③',14)
b+=lead(150,250,262,252)+num(136,250,'②',14)
b+=lead(470,220,360,240)+num(484,220,'①',14)
b+=txt(80,380,'図の左が体の右',12,'start',c='#5a5f75')
open(P+'z1/19.svg','w').write(svg(b,title='気管と気管支を前から見た模式図'))
# Z1-22 泌尿器系（後ろから）
KID="M0,-62 C30,-66 50,-36 48,0 C46,40 28,66 0,62 C-14,60 -22,48 -18,34 C-14,22 -6,14 -6,0 C-6,-14 -14,-22 -18,-34 C-22,-48 -14,-60 0,-62 Z"
b=''
for side,x in ((-1,214),(1,386)):
    b+=f'<g transform="translate({x},170) scale({side},1)"><path d="{KID}" fill="#e7a3a0" stroke="{INK}" stroke-width="2"/><path d="M-6,-10 C-14,-6 -16,6 -6,12" fill="#f7d6d4" stroke="{INK}" stroke-width="1.5"/></g>'
    b+=f'<path d="M{x-30*side},112 C{x-20*side},92 {x+10*side},84 {x+30*side},100 C{x+34*side},106 {x+30*side},114 {x+22*side},116 C{x+4*side},110 {x-14*side},110 {x-30*side},116 Z" fill="#f6c96b" stroke="{INK}" stroke-width="2"/>'
    b+=f'<path d="M{x-12*side},178 C{x-30*side},236 {300+34*side},270 {300+26*side},318" fill="none" stroke="{INK}" stroke-width="7"/><path d="M{x-12*side},178 C{x-30*side},236 {300+34*side},270 {300+26*side},318" fill="none" stroke="#f3e1a8" stroke-width="4"/>'
b+=f'<path d="M262,318 C262,302 338,302 338,318 C346,340 336,362 300,366 C264,362 254,340 262,318 Z" fill="#f3e1a8" stroke="{INK}" stroke-width="2"/><path d="M296,366 L296,384 M304,366 L304,384" stroke="{INK}" stroke-width="2"/>'
b+=lead(470,240,352,250)+num(484,240,'①',14)
b+=lead(470,170,412,166)+num(484,170,'②',14)
b+=lead(470,96,404,102)+num(484,96,'③',14)
b+=lead(470,340,338,340)+num(484,340,'④',14)
open(P+'z1/22.svg','w').write(svg(b,title='泌尿器系を後ろから見た模式図'))
# Z1-25 脳の正中断面（左が前）
b=f'<path d="M120,230 C96,170 120,96 200,70 C280,44 380,56 440,96 C492,130 500,196 470,236 C452,258 420,262 396,252 C380,246 360,244 340,250 C300,262 250,268 200,262 C160,258 132,252 120,230 Z" fill="#f3d9dc" stroke="{INK}" stroke-width="2.2"/>'
for d in ["M150,150 C170,130 190,140 200,120","M210,100 C230,110 250,92 270,96","M290,80 C300,100 320,90 340,96","M360,92 C372,112 396,108 410,124","M430,150 C440,170 460,168 470,186","M140,200 C160,190 176,206 196,196","M170,170 C190,160 210,176 228,160","M400,170 C420,160 432,186 452,190"]:
    b+=f'<path d="{d}" fill="none" stroke="#c99aa2" stroke-width="2"/>'
b+=f'<path d="M190,206 C220,160 330,150 390,190 C380,198 370,198 360,192 C320,170 240,176 206,212 C200,214 192,212 190,206 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'  # 脳梁
b+=f'<ellipse cx="300" cy="222" rx="42" ry="24" fill="#fbe7a1" stroke="{INK}" stroke-width="2"/>'  # 間脳
b+=f'<path d="M300,244 C292,270 290,296 294,326 C296,350 300,372 302,390 L326,390 C324,366 324,344 328,318 C332,292 336,268 336,244 Z" fill="#d7e7d8" stroke="{INK}" stroke-width="2"/>'  # 脳幹
b+=f'<path d="M296,280 C316,270 334,276 338,292 C336,310 316,316 298,308 Z" fill="#c4dcc6" stroke="{INK}" stroke-width="1.4"/>'  # 橋
b+=f'<path d="M360,262 C380,244 432,240 456,262 C476,282 466,318 436,328 C404,338 368,326 354,304 C346,290 348,274 360,262 Z" fill="#cfe0f3" stroke="{INK}" stroke-width="2"/>'  # 小脳
for i in range(5): b+=f'<path d="M{368+i*4},{276+i*10} C{396},{266+i*10} {428},{268+i*10} {452-i*3},{282+i*9}" fill="none" stroke="#8fb2d8" stroke-width="1.6"/>'
b+=lead(90,110,180,120)+num(78,108,'①',14)
b+=lead(200,300,282,230)+num(188,306,'②',14)
b+=lead(520,300,450,298)+num(534,300,'③',14)
b+=lead(220,370,300,360)+num(206,372,'④',14)
b+=txt(60,62,'← 前',13,'start')
open(P+'z1/25.svg','w').write(svg(b,title='脳の正中断面（模式図、左が前）'))
# Z1-23 刺激伝導系（前から、図の左＝体の右）
b=f'<path d="M222,120 L222,52 C222,46 250,46 250,52 L250,112" fill="#b9cdea" stroke="{INK}" stroke-width="2"/>'+txt(236,40,'上大静脈',10,c='#5a5f75')
b+=f'<path d="M310,110 C306,60 330,44 360,44 C392,44 410,64 410,104" fill="none" stroke="{INK}" stroke-width="26"/><path d="M310,110 C306,60 330,44 360,44 C392,44 410,64 410,104" fill="none" stroke="#e58a8a" stroke-width="22"/>'+txt(452,70,'大動脈',10,'start',c='#5a5f75')
b+=f'<path d="M206,120 C186,170 196,240 240,296 C280,340 330,366 370,374 C404,332 448,272 448,212 C448,162 428,120 390,106 C350,92 320,102 300,112 C280,98 240,92 206,120 Z" fill="#f3d0cc" stroke="{INK}" stroke-width="2.4"/>'
b+=f'<path d="M210,196 C260,188 310,184 420,180" fill="none" stroke="#c99a94" stroke-width="2" stroke-dasharray="6 5"/>'  # 房室の境
b+=f'<path d="M300,196 C310,260 336,330 366,370" fill="none" stroke="#c99a94" stroke-width="2" stroke-dasharray="6 5"/>'  # 中隔
b+=txt(246,150,'右心房',11,c='#9b6b66')+txt(380,146,'左心房',11,c='#9b6b66')+txt(248,252,'右心室',11,c='#9b6b66')+txt(380,252,'左心室',11,c='#9b6b66')
Y='#e0a400'
b+=f'<circle cx="232" cy="118" r="9" fill="{RED}" stroke="#fff" stroke-width="2"/>'
b+=f'<path d="M232,118 C250,150 280,178 296,196" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="3 4"/>'
b+=f'<circle cx="298" cy="198" r="8" fill="{RED}" stroke="#fff" stroke-width="2"/>'
b+=f'<path d="M298,206 L300,250" stroke="{Y}" stroke-width="5"/>'
b+=f'<path d="M300,250 C280,280 250,290 236,270 M300,250 C320,290 360,300 410,240 M300,250 C310,300 336,340 362,366 M262,284 C246,300 240,320 254,330 M360,292 C380,310 390,320 380,334" fill="none" stroke="{Y}" stroke-width="3"/>'
b+=lead(120,110,224,116)+num(108,110,'①',14)
b+=lead(470,196,306,198)+num(484,196,'②',14)
b+=lead(470,236,302,234)+num(484,236,'③',14)
b+=lead(470,330,384,330)+num(484,330,'④',14)
b+=txt(80,380,'図の左が体の右',12,'start',c='#5a5f75')
open(P+'z1/23.svg','w').write(svg(b,title='心臓の刺激伝導系（前から見た模式図）'))
# Z1-17 長骨の縦断面（成長期）
b=''
def end(y0,flip):
    s=-1 if flip else 1
    return f'M230,{y0} C230,{y0-s*40} 250,{y0-s*70} 300,{y0-s*72} C350,{y0-s*70} 370,{y0-s*40} 370,{y0}'
outer="M232,118 C226,84 252,56 300,54 C348,56 374,84 368,118 C364,140 344,150 340,170 L340,290 C344,310 364,320 368,342 C374,376 348,394 300,396 C252,394 226,376 232,342 C236,320 256,310 260,290 L260,170 C256,150 236,140 232,118 Z"
b+=f'<path d="{outer}" fill="#f2e2b8" stroke="{INK}" stroke-width="2.2"/>'
b+=f'<path d="M244,110 C244,84 264,66 300,66 C336,66 356,84 356,110 C352,124 344,130 340,140 L260,140 C256,130 248,124 244,110 Z" fill="#f7eccc" stroke="none"/>'  # 骨端（海綿骨）
b+=''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#e3cf9a"/>' for x,y in [(270,90),(300,84),(330,92),(284,110),(318,112),(262,124),(340,122),(300,128)])
b+=f'<path d="M248,140 C270,136 330,136 352,140" fill="none" stroke="#6aa0d8" stroke-width="5"/>'  # 骨端線（骨端軟骨）
b+=f'<path d="M248,312 C270,316 330,316 352,312" fill="none" stroke="#6aa0d8" stroke-width="5"/>'
b+=f'<path d="M276,170 L324,170 L324,290 L276,290 Z" fill="#f3b8b8" stroke="{INK}" stroke-width="1.4"/>'  # 髄腔
b+=f'<path d="M262,80 C276,58 324,58 338,80" fill="none" stroke="#b9d4f5" stroke-width="6"/>'  # 関節軟骨
b+=lead(470,66,332,70)+num(484,66,'①',14)
b+=lead(470,140,352,140)+num(484,140,'②',14)
b+=lead(470,230,332,230)+num(484,230,'③',14)
b+=lead(130,230,290,230)+num(116,230,'④',14)
b+=txt(214,100,'骨端',12,'end',c='#5a5f75')+txt(244,200,'骨幹',12,'end',c='#5a5f75')
open(P+'z1/17.svg','w').write(svg(b,title='長骨の縦断面（成長期、模式図）'))
# Z1-30 胃
b=f'<path d="M250,44 L270,44 L272,96" fill="none" stroke="{INK}" stroke-width="2"/>'
b+=f'<path d="M248,44 L248,96 C236,58 184,50 176,110 C172,160 184,214 206,256 C236,306 290,328 350,326 C410,324 446,296 466,262 L506,262 L506,232 L462,232 C430,262 380,272 340,258 C296,242 276,180 272,120 L272,44 Z" fill="#f3c6bd" stroke="{INK}" stroke-width="2.2"/>'
b+=f'<path d="M506,232 L560,232 L560,262 L506,262" fill="#f6e0c8" stroke="{INK}" stroke-width="2"/>'+txt(536,286,'十二指腸',11,c='#5a5f75')+txt(260,34,'食道',11,c='#5a5f75')
b+=f'<path d="M462,232 L466,262" stroke="{INK}" stroke-width="5"/>'
b+=f'<path d="M230,170 C250,220 300,270 360,290 M216,200 C240,250 290,296 350,306" fill="none" stroke="#d99a90" stroke-width="2"/>'
b+=lead(150,130,258,104)+num(138,130,'①',14)
b+=lead(150,70,196,86)+num(138,68,'②',14)+txt(0,0,'',1)
b+=lead(150,250,236,240)+num(138,252,'③',14)
b+=lead(500,330,464,252)+num(512,334,'④',14)
open(P+'z1/30.svg','w').write(svg(b,title='胃の模式図（前から見た図）'))
# Z1-26 細胞
b=f'<ellipse cx="300" cy="215" rx="230" ry="160" fill="#eef3fd" stroke="{INK}" stroke-width="2.4"/>'
b+=f'<circle cx="300" cy="212" r="62" fill="#e1d6f5" stroke="{INK}" stroke-width="2.2"/><circle cx="310" cy="200" r="16" fill="#9b86c9"/>'
for i in range(4):
    b+=f'<path d="M{222-i*8},{108+i*12} C{250},{88+i*10} {350},{88+i*10} {378+i*8},{108+i*12}" fill="none" stroke="#b6c8e6" stroke-width="3"/>'
b+=''.join(f'<circle cx="{232+j*22-i*6}" cy="{97+i*11}" r="2.4" fill="#6b7aa8"/>' for i in range(4) for j in range(7))
# ミトコンドリア
for cx,cy,r in [(150,230,-20),(190,300,15),(430,300,25)]:
    b+=f'<g transform="translate({cx},{cy}) rotate({r})"><ellipse rx="38" ry="18" fill="#f8d2b8" stroke="{INK}" stroke-width="2"/><path d="M-26,0 C-20,-12 -14,10 -8,-10 C-2,12 4,-12 10,10 C16,-12 22,8 26,0" fill="none" stroke="#c9825a" stroke-width="2"/></g>'
# ゴルジ装置
for i in range(4): b+=f'<path d="M{410-i*2},{160+i*12} C{440},{150+i*12} {470},{150+i*12} {496+i*2},{164+i*12}" fill="none" stroke="#e0a400" stroke-width="5"/>'
b+=''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fde7a0" stroke="#c99a1a" stroke-width="1.5"/>' for x,y in [(404,214),(424,226),(500,214),(486,148)])
# リソソーム
for x,y in [(240,330),(370,334)]:
    b+=f'<circle cx="{x}" cy="{y}" r="16" fill="#cfe9d4" stroke="{INK}" stroke-width="2"/>'+''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="2.4" fill="#4c8a5a"/>' for dx,dy in [(-5,-4),(5,-2),(-1,6),(6,6)])
b+=lead(90,240,116,236)+num(76,242,'①',14)
b+=lead(560,130,470,164)+num(566,124,'②',14)
b+=lead(130,150,262,206)+num(116,148,'③',14)
b+=lead(200,372,230,340)+num(186,374,'④',14)
open(P+'z1/26.svg','w').write(svg(b,title='細胞の模式図'))
