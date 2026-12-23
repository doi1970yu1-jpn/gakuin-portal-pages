import math, datetime as dt
D=math.pi/180
def jd_to_jst_date(jd):
    j=jd+0.5+9/24
    Z=int(j);F=j-Z
    if Z<2299161:A=Z
    else:
        al=int((Z-1867216.25)/36524.25);A=Z+1+al-al//4
    B=A+1524;C=int((B-122.1)/365.25);Dd=int(365.25*C);E=int((B-Dd)/30.6001)
    day=B-Dd-int(30.6001*E);m=E-1 if E<14 else E-13;y=C-4716 if m>2 else C-4715
    return dt.date(y,m,day)
def newmoon(k):
    T=k/1236.85
    JDE=2451550.09766+29.530588861*k+0.00015437*T*T-0.00000015*T**3+0.00000000073*T**4
    E=1-0.002516*T-0.0000074*T*T
    M=(2.5534+29.10535670*k-0.0000014*T*T)*D
    Mp=(201.5643+385.81693528*k+0.0107582*T*T)*D
    F=(160.7108+390.67050284*k-0.0016118*T*T)*D
    Om=(124.7746-1.56375588*k+0.0020672*T*T)*D
    c=(-0.40720*math.sin(Mp)+0.17241*E*math.sin(M)+0.01608*math.sin(2*Mp)+0.01039*math.sin(2*F)
       +0.00739*E*math.sin(Mp-M)-0.00514*E*math.sin(Mp+M)+0.00208*E*E*math.sin(2*M)-0.00111*math.sin(Mp-2*F)
       -0.00057*math.sin(Mp+2*F)+0.00056*E*math.sin(2*Mp+M)-0.00042*math.sin(3*Mp)+0.00042*E*math.sin(M+2*F)
       +0.00038*E*math.sin(M-2*F)-0.00024*E*math.sin(2*Mp-M)-0.00017*math.sin(Om)-0.00007*math.sin(Mp+2*M))
    return JDE+c-69/86400
def sunlon(jd):
    T=(jd-2451545)/36525
    L0=280.46646+36000.76983*T;M=(357.52911+35999.05029*T)*D
    C=(1.914602-0.004817*T)*math.sin(M)+(0.019993-0.000101*T)*math.sin(2*M)+0.000289*math.sin(3*M)
    om=(125.04-1934.136*T)*D
    return (L0+C-0.00569-0.00478*math.sin(om))%360
def chuki_dates(y0,y1):
    # dates (JST) when sun longitude crosses multiple of 30 (中気)
    out=[]
    jd=dt.date(y0,1,1).toordinal()+1721424.5
    end=dt.date(y1,12,31).toordinal()+1721424.5
    prev=sunlon(jd)
    while jd<end:
        n=jd+0.25;cur=sunlon(n)
        if int(prev//30)!=int(cur//30):
            a,b=jd,n
            for _ in range(40):
                mid=(a+b)/2
                if int(sunlon(mid)//30)==int(prev//30):a=mid
                else:b=mid
            out.append((jd_to_jst_date(b),int(cur//30)*30))
        jd=n;prev=cur
    return out
# new moons JST dates
k0=math.floor((2024-2000)*12.3685)
nms=[jd_to_jst_date(newmoon(k)) for k in range(k0,k0+70)]
ch=chuki_dates(2024,2030)
# month number: month containing 中気 of longitude L: L=330(雨水)->1月, 0->2, 30->3 ... formula m=((L/30)+2)%12 ; 330->1 ok? (11+2)%12=1
months=[]
for i in range(len(nms)-1):
    s,e=nms[i],nms[i+1]
    cs=[L for d,L in ch if s<=d<e]
    months.append([s,e,cs])
res=[]
for s,e,cs in months:
    if cs: m=((cs[0]//30)+2)%12 or 12; res.append([s,m,False])
    else: res.append([s,None,True])
for i,r in enumerate(res):
    if r[1] is None: r[1]=res[i-1][1]
for r in res:
    if dt.date(2025,1,1)<=r[0]<=dt.date(2029,2,1): print(r[0],r[1],'閏' if r[2] else '')
