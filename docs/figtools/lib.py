INK='#3a3f55';RED='#d9534f';BLUE='#2f6fd0'
SKIN='#f6dcc8';SKIN2='#eec3a6';BONE='#efe4cc';TOOTH='#fbfaf5';GUM='#f3b7c0';PULP='#f2c4c8'
def svg(body,w=600,h=400,title=None):
    t=f'<text x="{w/2}" y="28" text-anchor="middle" font-size="15" font-weight="bold" fill="{INK}">{title}</text>' if title else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" rx="16" fill="#fff"/><g font-family="Yu Gothic,Hiragino Sans,sans-serif" stroke-linejoin="round" stroke-linecap="round">{t}{body}</g></svg>'
def num(x,y,t,r=13):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}"/><text x="{x}" y="{y}" dy="0.36em" text-anchor="middle" font-size="{int(r*1.25)}" font-weight="bold" fill="#fff">{t}</text>'
def lead(x1,y1,x2,y2,c=INK):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="1.5"/><circle cx="{x2}" cy="{y2}" r="3" fill="{c}"/>'
def txt(x,y,s,size=13,anchor='middle',c=INK,bold=False):
    return f'<text x="{x}" y="{y}" dy="0.35em" text-anchor="{anchor}" font-size="{size}" fill="{c}"{" font-weight=\"bold\"" if bold else ""}>{s}</text>'
# 横顔（右向き）。幅 約310・高さ 340。transform で置く
HEAD=("M150,10 C230,8 262,48 266,104 C267,116 270,124 268,132 C266,140 262,144 266,152 "
      "C276,168 290,180 300,192 C302,198 296,204 284,204 C278,205 274,208 276,214 "
      "C278,220 284,224 284,230 C284,236 276,238 274,240 C282,244 284,252 278,258 "
      "C272,262 272,268 276,276 C284,290 278,302 262,304 C240,306 222,310 212,318 "
      "L208,340 L108,340 C108,300 102,276 90,256 C64,228 44,190 42,140 C40,70 84,12 150,10 Z")
HAIR="M42,150 C38,70 86,10 152,9 C214,8 252,34 262,78 C230,56 200,50 172,60 C150,70 140,96 128,120 C116,140 100,150 84,156 C70,160 54,160 42,150 Z"
EAR="M142,146 C142,132 160,128 168,140 C174,152 172,170 166,182 C162,192 158,204 148,204 C138,204 136,192 140,186 C144,178 140,160 142,146 Z"
def head(x,y,s=1.0,fill=SKIN,hair=True):
    k=1/s
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="{HEAD}" fill="{fill}" stroke="{INK}" stroke-width="{2*k}"/>'
            +(f'<path d="{HAIR}" fill="#6b5545" stroke="{INK}" stroke-width="{1.4*k}"/>' if hair else '')
            +f'<path d="{EAR}" fill="{SKIN2}" stroke="{INK}" stroke-width="{1.6*k}"/>'
            f'<path d="M152,152 C160,150 162,164 156,172" fill="none" stroke="{INK}" stroke-width="{1.2*k}"/>'
            f'<path d="M236,132 C244,126 256,126 262,130" fill="none" stroke="{INK}" stroke-width="{2*k}"/>'
            f'<path d="M240,148 C246,144 254,144 258,148 C254,152 246,152 240,148 Z" fill="#fff" stroke="{INK}" stroke-width="{1.4*k}"/><circle cx="254" cy="148" r="2.6" fill="{INK}"/>'
            f'<path d="M282,200 C276,196 272,196 270,200" fill="none" stroke="{INK}" stroke-width="{1.2*k}"/>'
            f'<path d="M274,240 C268,240 264,238 262,236" fill="none" stroke="{INK}" stroke-width="{1.3*k}"/>'
            f'<path d="M166,210 C176,248 196,276 232,296" fill="none" stroke="{INK}" stroke-width="{1*k}" opacity=".35"/>'
            '</g>')
def person_front(x,y,s=1.0,shirt='#dfe8fb',pants='#56607a'):
    k=1/s
    return (f'<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="{2*k}">'
      # 脚・靴
      f'<path d="M-46,190 L-50,330 L-12,330 L-4,200 L4,200 L12,330 L50,330 L46,190 Z" fill="{pants}"/>'
      f'<path d="M-52,330 L-10,330 L-8,342 L-58,342 Z M10,330 L52,330 L58,342 L8,342 Z" fill="#3a3f55"/>'
      # 腕
      f'<path d="M-62,62 C-80,70 -86,110 -88,150 L-90,200 C-90,210 -76,212 -74,200 L-68,140 L-62,100 Z" fill="{shirt}"/>'
      f'<path d="M62,62 C80,70 86,110 88,150 L90,200 C90,210 76,212 74,200 L68,140 L62,100 Z" fill="{shirt}"/>'
      f'<ellipse cx="-82" cy="212" rx="9" ry="12" fill="{SKIN}"/><ellipse cx="82" cy="212" rx="9" ry="12" fill="{SKIN}"/>'
      # 胴
      f'<path d="M-62,62 C-40,50 40,50 62,62 L56,140 L50,196 L-50,196 L-56,140 Z" fill="{shirt}"/>'
      f'<line x1="-50" y1="186" x2="50" y2="186" stroke-width="{1.4*k}"/>'
      # 首・頭
      f'<path d="M-12,30 L-12,54 C-6,60 6,60 12,54 L12,30 Z" fill="{SKIN}"/>'
      f'<path d="M-14,52 L0,66 L14,52" fill="none" stroke-width="{1.4*k}"/>'
      f'<ellipse cx="0" cy="0" rx="30" ry="36" fill="{SKIN}"/>'
      f'<path d="M-30,-2 C-34,-40 34,-46 30,-2 C24,-20 10,-26 0,-24 C-12,-26 -24,-20 -30,-2 Z" fill="#6b5545"/>'
      f'<ellipse cx="-32" cy="4" rx="5" ry="9" fill="{SKIN}"/><ellipse cx="32" cy="4" rx="5" ry="9" fill="{SKIN}"/>'
      f'<circle cx="-11" cy="2" r="2.6" fill="{INK}" stroke="none"/><circle cx="11" cy="2" r="2.6" fill="{INK}" stroke="none"/>'
      f'<path d="M-8,18 C-3,22 3,22 8,18" fill="none" stroke-width="{1.4*k}"/>'
      '</g>')
def badge(x,y):
    return f'<rect x="{x-9}" y="{y-12}" width="18" height="24" rx="3" fill="#ffd25a" stroke="{INK}" stroke-width="1.6"/><line x1="{x-5}" y1="{y-4}" x2="{x+5}" y2="{y-4}" stroke="{INK}" stroke-width="1.2"/>'
MAND=("M112,206 C104,226 100,250 96,276 C92,300 92,322 102,338 C112,348 124,352 140,352 "
      "C220,350 320,346 390,340 C408,338 418,330 430,332 C446,334 460,334 470,322 C480,310 482,290 480,262 "
      "C478,226 476,190 474,160 C472,150 468,142 462,134 C450,128 448,108 464,100 C480,92 502,94 508,106 "
      "C512,118 502,126 494,130 C488,136 484,142 482,150 C464,158 446,166 430,172 C420,150 410,120 398,92 "
      "C394,84 384,84 382,94 C376,130 370,166 362,196 C356,206 348,212 336,214 C260,214 180,212 112,206 Z")
def mand_teeth():
    out='';x=116
    spec=[('i',16),('i',16),('c',19),('p',22),('p',23),('m',34),('m',33)]
    for kind,w in spec:
        top={'i':154,'c':150,'p':164,'m':168}[kind];base=210
        if kind=='m':
            d=f"M{x},{base} L{x},{top+8} C{x+3},{top} {x+8},{top} {x+11},{top+5} C{x+14},{top} {x+20},{top} {x+23},{top+5} C{x+26},{top} {x+w},{top} {x+w},{top+8} L{x+w},{base} Z"
        elif kind=='c':
            d=f"M{x},{base} L{x+1},{top+18} C{x+4},{top+6} {x+w/2},{top-2} {x+w/2},{top} C{x+w/2+2},{top+2} {x+w-3},{top+8} {x+w-1},{top+18} L{x+w},{base} Z"
        elif kind=='p':
            d=f"M{x},{base} L{x+1},{top+10} C{x+4},{top+2} {x+w*0.4},{top-1} {x+w/2},{top} C{x+w*0.65},{top-1} {x+w-3},{top+3} {x+w-1},{top+10} L{x+w},{base} Z"
        else:
            d=f"M{x},{base} L{x+1},{top+6} C{x+2},{top} {x+w-2},{top} {x+w-1},{top+6} L{x+w},{base} Z"
        out+=f'<path d="{d}" fill="{TOOTH}" stroke="{INK}" stroke-width="1.6"/>';x+=w+2
    return out
def mandible(fill=BONE,teeth=True,foramen=True):
    s=(mand_teeth() if teeth else '')+f'<path d="{MAND}" fill="{fill}" stroke="{INK}" stroke-width="2.2"/>'
    s+=f'<path d="M112,206 C180,212 260,214 336,214" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".5"/>'
    s+=f'<path d="M330,250 C350,236 366,214 372,196" fill="none" stroke="#b8a47e" stroke-width="2"/>'  # 外斜線
    if foramen: s+=f'<ellipse cx="188" cy="276" rx="8" ry="6" fill="#7f6f52" stroke="{INK}" stroke-width="1.4"/>'
    return s
# ---- 歯（原点＝歯頸部の中央、上が歯冠。s で大きさ、flip で上下反転＝上顎）----
MOL_CROWN="M-42,0 C-50,-20 -52,-44 -46,-60 C-42,-70 -34,-72 -28,-66 C-22,-74 -12,-76 -6,-68 C0,-76 12,-76 18,-68 C24,-74 36,-74 40,-64 C48,-46 48,-20 42,0 Z"
MOL_ROOT="M-42,0 C-44,30 -44,70 -38,112 C-36,120 -26,120 -24,110 C-20,80 -14,50 -6,30 C-4,26 4,26 6,30 C12,48 16,80 20,110 C22,120 32,120 34,112 C42,70 44,30 42,0 Z"
MOL_DEJ="M-36,0 C-42,-18 -42,-40 -36,-52 C-20,-60 20,-60 34,-52 C40,-40 40,-18 36,0 Z"
MOL_PULP="M-22,-20 C-22,-34 -14,-36 -10,-30 C-4,-36 4,-36 10,-30 C14,-36 22,-34 22,-20 C22,-6 20,2 14,8 C6,4 -6,4 -14,8 C-20,2 -22,-6 -22,-20 Z"
MOL_CAN="M-18,4 C-22,40 -26,80 -31,108 M16,4 C20,40 24,80 27,108"
PM_CROWN="M-28,0 C-34,-18 -34,-40 -26,-54 C-18,-66 -8,-74 0,-76 C8,-74 18,-66 26,-54 C34,-40 34,-18 28,0 Z"
PM_ROOT="M-28,0 C-28,40 -20,90 -8,124 C-4,132 4,132 8,124 C20,90 28,40 28,0 Z"
PM_DEJ="M-22,0 C-28,-16 -28,-34 -22,-46 C-14,-58 -6,-62 0,-62 C6,-62 14,-58 22,-46 C28,-34 28,-16 22,0 Z"
PM_PULP="M-10,-24 C-10,-34 -4,-40 0,-40 C4,-40 10,-34 10,-24 C10,-10 8,0 6,10 L-6,10 C-8,0 -10,-10 -10,-24 Z"
PM_CAN="M0,8 C1,50 0,90 0,124"
def tooth(kind,x,y,s=1.0,flip=False,mode='n',extra=''):
    C,R,D,P,K={'m':(MOL_CROWN,MOL_ROOT,MOL_DEJ,MOL_PULP,MOL_CAN),'p':(PM_CROWN,PM_ROOT,PM_DEJ,PM_PULP,PM_CAN)}[kind]
    if mode=='x':  en,de,pu,st='#f4f4f4','#c9ccd3','#4a4f60','none'
    else:          en,de,pu,st='#fdfcf7','#f7e3a6',PULP,INK
    sw=2/s
    g=f'<g transform="translate({x},{y}) scale({s},{-s if flip else s})">'
    g+=f'<path d="{R}" fill="{de}" stroke="{st}" stroke-width="{sw}"/><path d="{C}" fill="{en}" stroke="{st}" stroke-width="{sw}"/>'
    g+=f'<path d="{D}" fill="{de}" stroke="none"/>'
    g+=f'<path d="{P}" fill="{pu}" stroke="none"/><path d="{K}" fill="none" stroke="{pu}" stroke-width="{7 if kind=="m" else 8}"/>'
    return g+extra+'</g>'

XBONE='#8e939f';XSOFT='#2b2f3a'
def socket(kind,x,y,s=1.0,flip=False,pdl=4,ld=3,pdlc='#3a3e4a'):
    R={'m':MOL_ROOT,'p':PM_ROOT}[kind];k=1/s
    g=f'<g transform="translate({x},{y}) scale({s},{-s if flip else s})">'
    g+=f'<path d="{R}" fill="{pdlc}" stroke="#f2f2f2" stroke-width="{(pdl+ld)*2*k}"/>'
    g+=f'<path d="{R}" fill="{pdlc}" stroke="{pdlc}" stroke-width="{pdl*2*k}"/>'
    return g+'</g>'
def xframe(x,y,w,h,crest):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{XSOFT}"/>'
            f'<path d="M{x},{crest} C{x+w*0.3},{crest-6} {x+w*0.7},{crest-6} {x+w},{crest} L{x+w},{y+h-10} Q{x+w},{y+h} {x+w-10},{y+h} L{x+10},{y+h} Q{x},{y+h} {x},{y+h-10} Z" fill="{XBONE}"/>')
def trab(x,y,w,h,n=60,seed=3):
    import random;r=random.Random(seed);o=''
    for _ in range(n):
        cx,cy=x+r.random()*w,y+r.random()*h;o+=f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{3+r.random()*6:.1f}" ry="{2+r.random()*4:.1f}" fill="#7d828e" opacity=".55"/>'
    return o
# 上顎中切歯（唇側から）原点＝歯頸部中央、上が切縁になるよう flip で使う（既定は切縁が上）
INC_C="M-28,0 C-31,-22 -33,-48 -31,-66 C-29,-74 -18,-76 0,-76 C18,-76 29,-74 31,-66 C33,-48 31,-22 28,0 C14,-8 -14,-8 -28,0 Z"
INC_R="M-28,0 C-14,-8 14,-8 28,0 C27,40 14,80 4,98 C2,102 -2,102 -4,98 C-14,80 -27,40 -28,0 Z"
INC_PULP="M-10,-30 C-10,-44 -4,-50 0,-50 C4,-50 10,-44 10,-30 C8,-10 4,20 2,90 L-2,90 C-4,20 -8,-10 -10,-30 Z"
def incisor(x,y,s=1.0,root=True,pulp=False,extra='',crownfill='#fdfcf7'):
    k=1/s;g=f'<g transform="translate({x},{y}) scale({s})">'
    if root: g+=f'<path d="{INC_R}" fill="#f7e3a6" stroke="{INK}" stroke-width="{2*k}"/>'
    g+=f'<path d="{INC_C}" fill="{crownfill}" stroke="{INK}" stroke-width="{2*k}"/>'
    if pulp: g+=f'<path d="{INC_PULP}" fill="{PULP}" stroke="none"/>'
    return g+extra+'</g>'
# 前歯を横から（左が唇側）。原点＝歯頸部、上が切縁
SAG_C="M-18,0 C-22,-30 -18,-62 -6,-84 C-3,-88 1,-88 2,-84 C6,-60 10,-38 14,-22 C20,-16 20,-6 14,0 Z"
SAG_R="M-18,0 L14,0 C14,40 8,80 2,104 C0,108 -2,108 -3,104 C-10,80 -16,40 -18,0 Z"
def sag(x,y,s=1.0,flip=False,crown='#e8eefc',rootc='#f7e3a6',root=True):
    k=1/s;sy=-s if flip else s;sx=-s if flip else s
    g=f'<g transform="translate({x},{y}) scale({s},{sy})">'
    if root: g+=f'<path d="{SAG_R}" fill="{rootc}" stroke="{INK}" stroke-width="{2*k}"/>'
    return g+f'<path d="{SAG_C}" fill="{crown}" stroke="{INK}" stroke-width="{2*k}"/></g>'
def gum_band(x1,x2,y,h=60,c=GUM):
    return f'<path d="M{x1},{y} L{x2},{y} L{x2},{y+h} L{x1},{y+h} Z" fill="{c}" stroke="{INK}" stroke-width="2"/>'
