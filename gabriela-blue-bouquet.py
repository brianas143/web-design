"""
a bouquet, written in code (v2) — for Gabriela, in the original colors.

Adapted from the Python bouquet supplied by the user, credited in the
original to Red Ivan Clay. The original v2 flower, leaf and wrapping palettes are retained.

space = pause spin | + / - = speed | r = reverse | q = quit
Set BOUQUET_TO, BOUQUET_FROM, BOUQUET_MESSAGE, BOUQUET_INTRO, BOUQUET_FPS,
BOUQUET_SPIN, BOUQUET_TILT or BOUQUET_CAMERA_DISTANCE to customize.
Run with Python 3 in a true-color terminal. No dependencies.
"""
import math
import os
import random
import shutil
import sys
import textwrap
import time

def _env_float(name, default, minimum=None):
    try:
        v = float(os.getenv(name, default))
        if not math.isfinite(v): v = default
    except (TypeError, ValueError):
        v = default
    return max(minimum, v) if minimum is not None else v

def _env_text(name, default):
    return os.environ.get(name, default)

def _env_flag(name, default):
    v = os.getenv(name)
    return default if v is None else v.strip().lower() not in ("0", "false", "no", "off", "")

TO_NAME = _env_text("BOUQUET_TO", "Gabriela")
FROM_NAME = _env_text("BOUQUET_FROM", "")
NOTE = _env_text("BOUQUET_MESSAGE", "Gabriela, I’m sorry. I love having you in my life, and I hope we can be okay again. Hope these make you smile. ♡")
SIGNATURE = _env_text("BOUQUET_SIGNATURE", FROM_NAME)
FPS = max(1, int(_env_float("BOUQUET_FPS", 24, 1)))
SPIN_SPEED = _env_float("BOUQUET_SPIN", 0.55)
TILT = _env_float("BOUQUET_TILT", 0.30)
CAM_DIST = _env_float("BOUQUET_CAMERA_DISTANCE", 4.0, 2.0)
INTRO = _env_flag("BOUQUET_INTRO", True)
NUM_HEARTS, NUM_PETALS = 16, 26
HEART = "♥"
SHADE, PETAL_SHADE, CORE_SHADE, PETAL_CHARS = ".:-=+*%@", ".:+*#%", ".:-=+*", ",'`."
RESET = "\033[0m"

def palette(*hexes):
    return tuple(tuple(bytes.fromhex(h)) for h in hexes)

# Original xterm-256 flower palettes converted to RGB.
DAISY_WHITE = palette("808080","a8a8a8","c6c6c6","e4e4e4","eeeeee","ffffff")
ASTER = palette("5f0087","875faf","8787af","af87d7","d7afff","d7d7ff")
ROSE_RED = palette("5f0000","870000","af005f","d7005f","ff005f","ff5f87","ff87af")
ROSE_BLUSH = palette("875f5f","af5f87","d787af","d7afaf","ffafaf","ffd7d7","ffffff")
ROSE_PEACH = palette("af5f00","d75f00","d78700","ff875f","ffaf5f","ffaf87","ffd7af")
ROSE_LAV = palette("5f0087","875faf","8787af","af87d7","afafff","d7afff","d7d7ff")
ROSE_CORAL = palette("870000","af0000","d70000","d75f00","ff5f5f","ff875f","ffaf87")
SUN_PETAL = palette("af5f00","d78700","d7af00","ffaf00","ffd700","ffff5f")
SUN_CENTER = palette("5f0000","5f5f00","875f00","875f00","af5f00","af8700")
GOLD_CENTER = palette("875f00","af8700","d7af00","ffaf00","ffd700")
SAKURA_PAL = palette("af5f87","d75f87","d787af","ff87af","ffafd7","ffd7d7","ffffff")
SAKURA_CENTER = palette("87005f","af005f","d70087","ff0087","ffd7af")
LILY_PINK = palette("87005f","af005f","d7005f","ff5faf","ff87af","ffafd7","ffd7ff")
LILY_WHITE = palette("af8787","d7afaf","d7d7af","ffd7d7","ffffd7","ffffff")
LILY_CENTER = palette("878700","af8700","d78700","ffaf00","ffd700")
TULIP_RED = palette("5f0000","870000","af0000","d70000","ff0000","ff5f5f")
TULIP_PINK = palette("af5f87","d75f87","ff5faf","ff87af","ffafd7","ffd7ff")
TULIP_YELLOW = palette("af8700","d7af00","ffaf00","ffd700","ffff00","ffffaf")
TULIP_PURPLE = palette("5f0087","8700af","875faf","af5fd7","af87d7","d7afff")
BLUE = palette("5f5faf","5f87d7","5f87ff","5fafff","87afff","87d7ff","afd7ff")
LAVENDER = palette("5f0087","5f00af","875faf","875fd7","af5fd7","af87d7","d7afff")
GREENS = palette("005f00","008700","008700","00af00","00af5f","5faf5f","5fd75f","87d787")
EUCALYPTUS = palette("005f00","008700","00875f","00af5f","5f875f","5faf87","87af5f","87af87","87d787")
CORE_GREEN = palette("005f00","005f00","005f5f","008700","00875f","00af00")
PAPER_PINK = palette("875f5f","af5f87","d75f87","d78787","ff87af","ffafaf","ffd7d7")
PAPER_LAV = palette("875faf","8787af","af87d7","afafd7","d7afff","d7d7ff","ffd7ff")
PAPER_CREAM = palette("87875f","af875f","afaf87","d7af87","d7d7af","ffd7af","ffffd7","ffffff")
TISSUE = palette("af8787","d787af","d7afaf","ffafd7","ffd7d7","ffd7ff","ffffff")
TISSUE_LAV = palette("875faf","8787af","af87d7","afafff","d7afff","d7d7ff","ffd7ff")
RIBBON = palette("5f0000","870000","af0000","d70000","ff005f","ff5f87","ffafaf","ffffff")
HEART_PRINT = palette("87005f","af005f","d7005f","ff005f")
TWINE = palette("875f00","af875f","d7af87","ffd7af")
TAG_PAL = palette("af875f","d7af87","d7d7af","ffd7af","ffffd7","ffffff")
CUT_END = palette("afd7af","d7d7af","ffffd7")
HEART_COLORS = palette("d7005f","ff005f","ff5f87","ff5faf","ff87af","ffafd7")
PETAL_COLORS = palette("d787af","ff87af","ffafaf","ffafd7","ffd7d7","ffd7ff")
MSG_COLORS = palette("d7005f","d75f87","ff5faf","ff87af","ffafd7","ffd7ff","ffafd7","ff87af","ff5faf","d75f87")
STARS = palette("585858","9e9e9e","d0d0d0","ffffff")

PIVOT_Y, TOP_Y, INV_2PI, AMBIENT = 0.22, 1.06, 1/(2*math.pi), 0.34
CEN, DOME, CORE_R, NECK, STEM_CUT = (0.0,0.14,0.0), 0.68, 0.50, (0,-0.10,0), 0.24
Y0,Y1,R0,R1,BY = -0.30,0.30,0.05,0.44,-0.06
KC = (R1-R0)/(Y1-Y0)
ROSE,SUN,DAISY,SAKURA,LILY,TULIP,HYDRA=range(7)
RADIAL={ROSE:1.0,SUN:.99,DAISY:.98,SAKURA:1.0,LILY:1.04,TULIP:1.10,HYDRA:.96}
SPEC={
 ROSE:(0,.50,0,.45,0,None), SUN:(.46,.50,.20,.10,18,SUN_CENTER),
 DAISY:(.30,.62,.15,.10,13,GOLD_CENTER), SAKURA:(.13,.56,.35,.05,5,SAKURA_CENTER),
 LILY:(.15,.50,.50,.10,6,LILY_CENTER)}
NTAB=96
LEAF_OFFS=[(-.7,0),(-.3,-.45),(-.3,0),(-.3,.45),(.1,-.5),(.1,0),(.1,.5),(.5,0)]

def norm(v):
    m=math.sqrt(sum(a*a for a in v)) or 1
    return tuple(a/m for a in v)
LX,LY,LZ=norm((-.45,.6,.66))

def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def basis(axis):
    u=norm(cross((0,1,0) if abs(axis[1])<.9 else (1,0,0),axis))
    return u,cross(axis,u)
def add(p,d,k): return tuple(a+b*k for a,b in zip(p,d))
def dist(a,b): return math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))
def bounded(v): return min(.999,max(0,v))
def palette_index(brightness,pal): return min(len(pal)-1,max(0,int(brightness*len(pal))))
def ease_out_back(x):
    x=min(1,max(0,x)); c1=1.70158
    return 1+(c1+1)*(x-1)**3+c1*(x-1)**2
def _rot(v,ca,sa,ct,st):
    xr=v[0]*ca-v[2]*sa; zr=v[0]*sa+v[2]*ca
    return xr,v[1]*ct-zr*st,v[1]*st+zr*ct
def cone_r(y): return max(R0,R0+KC*(y-Y0))
def on_cone(xo,y,lift):
    rad=cone_r(y); phi=max(-1.5,min(1.5,xo/rad)); sp,cp=math.sin(phi),math.cos(phi)
    return rad*sp,rad*cp+lift,norm((sp,-KC,cp))

def _tables(kind,petals):
    reach,tone=[],[]
    for i in range(NTAB):
        ph=(i+.5)/NTAB*2*math.pi; r,tn=1.,0.
        if kind==ROSE: r=.90+.10*math.cos(5*ph)
        elif kind in (DAISY,SUN):
            c=abs(math.cos(petals*ph/2)); r=.34+.66*c**1.2 if kind==DAISY else .52+.48*c**.7; tn=.14*(c-.5)
        elif kind==SAKURA:
            pa=(ph*5/(2*math.pi))%1.; r=.64+.36*max(0,math.sin(math.pi*pa))**.6; dn=abs(pa-.5)
            if dn<.07:r-=.18*(1-dn/.07)
            tn=-.2*math.exp(-((pa-.5)/.09)**2)
        elif kind==LILY:
            r=.28+.72*abs(math.cos(3*ph))**1.6; tn=-.22*math.exp(-(math.sin(3*ph)/.22)**2)
        reach.append(r);tone.append(tn)
    return reach,tone

class Flower:
    def __init__(self,kind,pos,axis,pal,R,seed,delay):
        self.kind,self.pos,self.axis,self.pal,self.R=kind,pos,axis,pal,R
        self.seed,self.delay=seed,delay;self.u,self.v=basis(axis)
        self.cr,self.base,self.slope,self.cup,petals,self.cpal=SPEC.get(kind,(0,.5,0,0,0,None))
        self.reach,self.tone=_tables(kind,petals)

class Scene: pass

def build_scene(density=1.0):
    rnd=random.Random(21); K=max(.6,min(1.6,density)); n1=lambda n:max(3,int(n*K)); pts=[]
    def P(x,y,z,n,pal,tone=0,two=True,ov=None,zb=0):
        pts.append((x,y,z,n[0],n[1],n[2],pal,tone,two,ov,zb))
    wish=[(ROSE,pal,.175) for pal in (ROSE_RED,ROSE_BLUSH,ROSE_PEACH,ROSE_LAV,ROSE_CORAL,ROSE_BLUSH,ROSE_RED,ROSE_PEACH)]
    wish += [(SUN,SUN_PETAL,.21),(SUN,SUN_PETAL,.20)]
    wish += [(LILY,pal,.185) for pal in (LILY_PINK,LILY_WHITE,LILY_PINK)]
    wish += [(SAKURA,SAKURA_PAL,.135)]*5+[(DAISY,DAISY_WHITE,.125)]*4+[(DAISY,ASTER,.125)]
    wish += [(TULIP,pal,.13) for pal in (TULIP_RED,TULIP_PINK,TULIP_YELLOW,TULIP_PURPLE)]+[(HYDRA,BLUE,.11)]*3
    placed,slots=[],[]; shi=math.sin(math.radians(86))
    for idx in sorted(range(len(wish)),key=lambda i:-wish[i][2]):
        kind,pal,R=wish[idx]; slo=math.sin(math.radians(40 if kind==TULIP else 12));factor=.82
        for attempt in range(480):
            if attempt and attempt%80==0:factor*=.92
            s=rnd.uniform(slo,shi);c=math.sqrt(1-s*s);az=rnd.uniform(0,2*math.pi);d=(c*math.cos(az),s,c*math.sin(az))
            pos=add(CEN,d,DOME*RADIAL[kind]*rnd.uniform(.97,1.04))
            if all(dist(pos,q)>=factor*(R+Rq) for q,Rq in placed):break
        placed.append((pos,R));slots.append((kind,pal,R,pos,d))
    slots.sort(key=lambda s:s[4][1]);flowers=[]
    for rank,(kind,pal,R,pos,d) in enumerate(slots):
        axis=norm((d[0]+rnd.uniform(-.18,.18),d[1]+rnd.uniform(-.08,.20),d[2]+rnd.uniform(-.18,.18)))
        base=add(pos,axis,-.03)
        if base[1]>STEM_CUT:
            tcut=(base[1]-STEM_CUT)/(base[1]-NECK[1]);ns=n1(22)
            for j in range(ns):
                tt=tcut*j/(ns-1);p=tuple(a+(b-a)*tt for a,b in zip(base,NECK))
                P(*p,(axis[0],0,axis[2]),GREENS,-.25)
        if kind==HYDRA:
            for _ in range(n1(70)):
                v=norm(tuple(rnd.gauss(0,1) for _ in range(3)));q=add(pos,v,R*rnd.uniform(.78,1))
                P(*q,v,BLUE,rnd.uniform(-.1,.12),False,rnd.choice("*o+*"))
            continue
        flowers.append(Flower(kind,pos,axis,pal,R,rnd.uniform(0,6.28),.45+rank*.085+rnd.uniform(0,.12)))
    def leaf(q,e,f,ln,wd,tone):
        n=norm(cross(e,f))
        for a,b in LEAF_OFFS:
            p=tuple(q[i]+e[i]*a*ln+f[i]*b*wd for i in range(3))
            P(*p,n,EUCALYPTUS,tone-.10+.10*a-.05*abs(b))
    for i in range(10):
        az=(i+rnd.uniform(0,.8))/10*2*math.pi;c,s=math.cos(az),math.sin(az)
        d=norm((c,rnd.uniform(.15,.7),s));side=(-s,0,c);base=(.30*c,.27,.30*s)
        Ls,droop=rnd.uniform(.42,.58),rnd.uniform(.10,.22)
        def sp(u):return (base[0]+d[0]*Ls*u,base[1]+d[1]*Ls*u-droop*u*u,base[2]+d[2]*Ls*u)
        nst=n1(12)
        for j in range(nst):P(*sp(j/(nst-1)),(c,.3,s),EUCALYPTUS,-.2)
        for k in range(6):
            u=.28+.12*k;p,p2=sp(u),sp(min(1,u+.05));tang=norm(tuple(b-a for a,b in zip(p,p2)))
            for sgn in (-1,1):
                e=norm((tang[0]+side[0]*sgn*.9,tang[1],tang[2]+side[2]*sgn*.9));f=norm(cross(e,(0,1,0)))
                if f==(0,0,0):f=basis(e)[0]
                leaf(add(p,e,.03),e,f,.062-.012*k/5,.034,rnd.uniform(-.08,.08))
    for i in range(8):
        a=(i+.5)/8*2*math.pi+rnd.uniform(-.1,.1);c,s=math.cos(a),math.sin(a)
        base=(.30*c,.27,.30*s);d=norm((c,.30+rnd.uniform(-.1,.15),s));side=(-s,0,c);n=norm(cross(side,d));Ll,W=rnd.uniform(.30,.40),.075;nu,nv=n1(24),n1(9)|1
        for ti in range(nu):
            t=ti/(nu-1);wid=W*math.sin(math.pi*t**.85)*(1+.10*math.sin(26*t))
            for wi in range(nv):
                w=wi/(nv-1)*2-1;rib=.22 if wi==nv//2 else 0
                P(base[0]+d[0]*Ll*t+side[0]*wid*w+n[0]*.03*w*w,base[1]+d[1]*Ll*t-.16*t*t+n[1]*.03*w*w,base[2]+d[2]*Ll*t+side[2]*wid*w+n[2]*.03*w*w,n,GREENS,rib-.28-.15*abs(w))
    for i in range(7):
        az=i/7*2*math.pi+rnd.uniform(-.3,.3);el=math.radians(rnd.uniform(48,80));d=(math.cos(el)*math.cos(az),math.sin(el),math.cos(el)*math.sin(az));bu,bv=basis(d);r_end=rnd.uniform(.95,1.07)
        nr=n1(14)
        for j in range(nr):
            q=add(CEN,d,.45+(r_end*.78-.45)*j/(nr-1));P(*q,(d[0],0,d[2]),GREENS,-.1)
        nb=n1(16)
        for j in range(nb):
            rr=r_end*.76+(r_end-r_end*.76)*j/(nb-1)
            for k in range(3):
                ak=k/3*2*math.pi+j*1.7;off=.013*(1-.5*j/nb);q=add(add(add(CEN,d,rr),bu,off*math.cos(ak)),bv,off*math.sin(ak))
                P(*q,d,LAVENDER,rnd.uniform(-.1,.12),False,";" if k else ":",.01)
    rings=n1(52);two_pi=2*math.pi
    for i in range(rings):
        t=i/(rings-1);r=R0+(R1-R0)*t;cnt=max(10,int(170*r*K))
        for j in range(cnt):
            ph=(j+rnd.random()*.9)/cnt*two_pi;c,s=math.cos(ph),math.sin(ph);cuff=t>.9
            rr=r*(1+.05*(.3+.7*t)*math.sin(7*ph+1.3*t))
            if cuff:rr*=1+.08*(t-.9)/.1
            y=Y0+(Y1-Y0)*t+.045*(abs(math.sin(5*ph+.3))-.55)*t**4
            d=(ph-(.7+2.1*t)+math.pi)%two_pi-math.pi;tone=.30+.17*math.cos(7*ph+1.3*t)-.14*(1-t)
            if cuff:pal,tone=PAPER_CREAM,tone+.10
            elif abs(d)<.55:
                pal=PAPER_LAV
                if abs(abs(d)-.55)<.05:tone+=.30
            else:pal=PAPER_PINK
            P(rr*c,y,rr*s,norm((c,-KC,s)),pal,tone)
    for k in range(7):
        t=.14+.11*k;r=R0+(R1-R0)*t;cnt=max(5,int(r*17*K))
        for j in range(cnt):
            ph=(j+.5*(k%2))/cnt*two_pi;d=(ph-(.7+2.1*t)+math.pi)%two_pi-math.pi
            if abs(d)<.68:continue
            c,s=math.cos(ph),math.sin(ph);rr=r*(1+.05*(.3+.7*t)*math.sin(7*ph+1.3*t))*1.012
            P(rr*c,Y0+(Y1-Y0)*t,rr*s,norm((c,-KC,s)),HEART_PRINT,.30,False,HEART,.03)
    def collar(ya,yb,ra,rb,nrings,k_cnt,pal,crink,rim_amp,phase):
        nr=n1(nrings);slope=(rb-ra)/(yb-ya)
        for i in range(nr):
            t=i/(nr-1);r=ra+(rb-ra)*t**.8;cnt=max(10,int(k_cnt*r*K))
            for j in range(cnt):
                ph=(j+rnd.random())/cnt*two_pi;c,s=math.cos(ph),math.sin(ph)
                rr=r*(1+crink*t*(math.sin(9*ph+3*t+phase)+.5*math.sin(23*ph+phase)));y=ya+(yb-ya)*t+rim_amp*t**3*(abs(math.sin(6.5*ph+phase))-.5)
                tone=.18+.22*math.cos(9*ph+3*t+phase)+.10*math.sin(23*ph)-.10*(1-t)
                P(rr*c,y,rr*s,norm((c,-slope*.8,s)),pal,tone)
    collar(.24,.45,.34,.66,18,120,TISSUE,.07,.07,.4)
    collar(.24,.56,.32,.50,14,100,TISSUE_LAV,.06,.06,2.)
    br=cone_r(BY)+.012;nb=n1(110)
    for j in range(nb):
        ph=j/nb*two_pi;c,s=math.cos(ph),math.sin(ph)
        for dy in (-.016,-.005,.005,.016):
            rr=br+KC*dy;P(rr*c,BY+dy,rr*s,(c,-.1,s),RIBBON,.28+.12*math.sin(3*ph)+(.12 if dy==.005 else 0))
    k0y,k0z=BY,cone_r(BY)+.03;e1=(1,0,0);e2=norm((0,1,KC));nB=norm((0,-KC,1))
    def bow(xx,yy,h):return (xx,k0y+yy*e2[1]+nB[1]*h,k0z+yy*e2[2]+nB[2]*h)
    L,W=.20,.075;nu,nv=n1(24),n1(9)
    for side in (-1,1):
        alpha=.42;dx2,dy2=side*math.cos(alpha),math.sin(alpha);px,py=-dy2,dx2
        for iu in range(nu):
            u=.06+.94*iu/(nu-1);wv=W*max(0,math.sin(math.pi*u**.8))**.8*min(1,.35+u*1.2)
            for iv in range(nv):
                v=iv/(nv-1)*2-1;xx=dx2*L*u+px*wv*v;yy=dy2*L*u+py*wv*v
                tone=.26-.34*(1-abs(v))*math.sin(math.pi*u)+(.1 if abs(v)>.8 else 0)
                P(*bow(xx,yy,.010),nB,RIBBON,tone,True,None,.01)
    for i in range(6):
        for j in range(6):P(*bow((i/5*2-1)*.030,(j/5*2-1)*.026,.020),nB,RIBBON,.40-.08*j/5,True,None,.02)
    for i in range(9):
        a=i/9*two_pi+rnd.uniform(-.2,.2);ca_,sa_=math.cos(a),math.sin(a);spread=rnd.uniform(.02,.07);ey=-.56-rnd.uniform(0,.03);ns=n1(26)
        for j in range(ns):
            t=j/(ns-1);rad=.02+(spread-.02)*t
            P(rad*ca_,(Y0+.04)+(ey-Y0-.04)*t,rad*sa_,(ca_,0,sa_),GREENS)
        P(spread*ca_,ey,spread*sa_,(ca_,-1,sa_),CUT_END,.2,True,"o",.01)
    for yy in (-.43,-.445):
        for j in range(24):P(.055*math.cos(j/24*two_pi),yy,.055*math.sin(j/24*two_pi),(math.cos(j/24*two_pi),0,math.sin(j/24*two_pi)),TWINE,.25,True,None,.02)
    babies=[]
    for _ in range(n1(130)):
        a=rnd.random()*two_pi;el=rnd.uniform(.15,1.45);rr=rnd.uniform(.62,.88)
        babies.append((rr*math.cos(a)*math.cos(el),CEN[1]+rr*math.sin(el),rr*math.sin(a)*math.cos(el),rnd.uniform(0,6.28)))
    sparkles=[]
    for _ in range(40):
        a=rnd.random()*two_pi;rr=rnd.uniform(.80,1.05)
        sparkles.append((rr*math.cos(a),rnd.uniform(-.3,1),rr*math.sin(a),rnd.uniform(0,6.28),rnd.uniform(1.5,4)))
    flies=[(rnd.uniform(.85,1.15),rnd.uniform(-.2,.9),rnd.uniform(.4,.9)*rnd.choice((-1,1)),rnd.uniform(0,6.28)) for _ in range(12)]
    stars=[(rnd.random(),rnd.random(),rnd.uniform(0,6.28),rnd.uniform(.6,2.2)) for _ in range(70)]
    sc=Scene();sc.pts,sc.flowers,sc.babies,sc.sparkles,sc.flies,sc.stars,sc.K=pts,flowers,babies,sparkles,flies,stars,K
    return sc

def dynamic_points(t,K):
    out=[];nu,nv=max(8,int(24*K)),max(3,int(5*K))
    for side in (-1,1):
        for i in range(nu):
            u=i/(nu-1);sway=.035*math.sin(t*1.7+side*.9+u*2)*u;xo=side*(.040+.065*u)+sway;y=BY-.045-.30*u
            for j in range(nv):
                v=j/(nv-1)*2-1
                if u>1-.14*(1-abs(v)):continue
                x,z,nn=on_cone(xo+.020*v,y,.016);out.append((x,y,z,*nn,RIBBON,.28+.2*math.sin(5*u+side)+.08*(1-abs(v)),True,None,.015))
    nc=max(14,int(28*K))
    for k in range(4):
        side=-1 if k%2==0 else 1;ph0=k*1.3
        for i in range(nc):
            u=i/(nc-1);sway=.03*math.sin(t*1.9+k)*u;xo=side*(.050+.05*u+.012*k)+.016*math.sin(u*math.pi*7+ph0)*(.3+u)+sway;y=BY-.05-(.20+.03*k)*u
            x,z,nn=on_cone(xo,y,.018+.018*math.cos(u*math.pi*7+ph0)*u);out.append((x,y,z,*nn,RIBBON,.32+.2*math.cos(u*20+k),True,None,.02))
    th=.16*math.sin(t*1.25);ax,ay=math.sin(th),-math.cos(th);px,py=math.cos(th),math.sin(th);p0x,p0y,ls=0,BY-.02,.07;tx,ty=p0x+ax*ls,p0y+ay*ls
    for k in range(6):
        u=k/5;x,z,nn=on_cone(p0x+ax*ls*u,p0y+ay*ls*u,.040);out.append((x,p0y+ay*ls*u,z,*nn,TWINE,0,True,None,.01))
    hw,hh=.050,.068;gx,gy=max(5,int(6*K)),max(7,int(8*K))
    for i in range(gx):
        for j in range(gy):
            qx=(i/(gx-1)*2-1)*hw;qy=j/(gy-1)*2*hh;edge=i in (0,gx-1) or j in (0,gy-1)
            x,z,nn=on_cone(tx+px*qx+ax*qy,ty+py*qx+ay*qy,.046);out.append((x,ty+py*qx+ay*qy,z,*nn,TAG_PAL,0 if edge else .26,True,None,.02))
    x,z,nn=on_cone(tx+ax*hh,ty+ay*hh,.046);out.append((x,ty+ay*hh,z,*nn,HEART_PRINT,.5,False,HEART,.06))
    return out

def layout(cols,rows,msg_rows):
    view_rows=max(6,rows-msg_rows-1)
    return view_rows,max(1.,min((view_rows-2)/1.80,(cols-2)/3.5))

def draw_core(cam,zbuf,chars,colors,view_rows,cols):
    ca,sa,ct,st,cx,cy,sxs,scale=cam;x,y,z=CEN;xr=x*ca-z*sa;zr=x*sa+z*ca;yp=y-PIVOT_Y;yt=yp*ct-zr*st;zt=yp*st+zr*ct
    f=CAM_DIST/(CAM_DIST-zt);fx,fy=cx+xr*f*sxs,cy-yt*f*scale;rx,ry=CORE_R*f*sxs,CORE_R*f*scale
    for row in range(max(0,int(fy-ry)-1),min(view_rows,int(fy+ry)+2)):
        dy=(row+.5-fy)/ry;zrow,crow,clrow=zbuf[row],chars[row],colors[row]
        for col in range(max(0,int(fx-rx)-1),min(cols,int(fx+rx)+2)):
            dx=(col+.5-fx)/rx;q=dx*dx+dy*dy
            if q>=1:continue
            nzv=math.sqrt(1-q);zz=zt+CORE_R*nzv
            if zz<=zrow[col]:continue
            oy,oz=-dy*CORE_R,nzv*CORE_R;yw=CEN[1]+oy*ct+oz*st
            if yw<.27:continue
            ox=dx*CORE_R;zr2=-oy*st+oz*ct;xo=ox*ca+zr2*sa;zo=-ox*sa+zr2*ca
            k=((int((xo+4)*20)*73856093)^(int((yw+4)*20)*19349663)^(int((zo+4)*20)*83492791))&7
            dot=dx*LX-dy*LY+nzv*LZ;b=bounded(.30+.35*max(0,dot)+(k-3.5)*.035)
            zrow[col]=zz;crow[col]=CORE_SHADE[int(b*len(CORE_SHADE))];clrow[col]=CORE_GREEN[palette_index(b,CORE_GREEN)]

def draw_points(plist,cam,zbuf,chars,colors,view_rows,cols):
    ca,sa,ct,st,cx,cy,sxs,scale=cam
    for x,y,z,nx,ny,nz,pal,tone,two,ov,zb in plist:
        xr=x*ca-z*sa;zr=x*sa+z*ca;yp=y-PIVOT_Y;yt=yp*ct-zr*st;zt=yp*st+zr*ct;f=CAM_DIST/(CAM_DIST-zt)
        col,row=int(cx+xr*f*sxs),int(cy-yt*f*scale)
        if not (0<=row<view_rows and 0<=col<cols):continue
        zz=zt+zb
        if zz<=zbuf[row][col]:continue
        nxr=nx*ca-nz*sa;nzr=nx*sa+nz*ca;nyt=ny*ct-nzr*st;nzt=ny*st+nzr*ct;dot=nxr*LX+nyt*LY+nzt*LZ
        if two and dot<0:dot=-dot*.55
        b=bounded(AMBIENT+.70*max(0,dot)+tone);zbuf[row][col]=zz;chars[row][col]=ov or SHADE[int(b*len(SHADE))];colors[row][col]=pal[palette_index(b,pal)]

def raster_flower(fl,g,t,cam,zbuf,chars,colors,view_rows,cols):
    ca,sa,ct,st,cx,cy,sxs,scale=cam;x,y,z=fl.pos;xr=x*ca-z*sa;zr=x*sa+z*ca;yp=y-PIVOT_Y;yt=yp*ct-zr*st;zt=yp*st+zr*ct;f=CAM_DIST/(CAM_DIST-zt)
    fx,fy=cx+xr*f*sxs,cy-yt*f*scale;R=fl.R*g*(1+.03*math.sin(t*1.6+fl.seed));dim=-.4*(1-min(1,max(0,(zt+.6)/1.2)));pal=fl.pal;Rx,Ry=R*f*sxs,R*f*scale;PS,NP=PETAL_SHADE,len(PETAL_SHADE)
    if fl.kind==TULIP:
        rx,ry=Rx*.8,Ry*1.35
        if ry<.5:return
        for row in range(max(0,int(fy-ry)-1),min(view_rows,int(fy+ry)+2)):
            dy=(row+.5-fy)/ry;v=(1-dy)/2
            if not 0<=v<=1:continue
            hw=.62*math.sin(math.pi*.5*min(1,v*1.5+.05))
            if hw<=0:continue
            for col in range(max(0,int(fx-rx)-1),min(cols,int(fx+rx)+2)):
                dx=(col+.5-fx)/rx
                if abs(dx)>hw:continue
                xn=dx/hw
                if v>.72+.28*math.cos(1.5*math.pi*xn)**2 or zt+.03<=zbuf[row][col]:continue
                seam=-.25 if abs(abs(xn)-.33)<.12 and v>.3 else 0;rim=-.25 if abs(xn)>.84 or v<.06 else 0
                b=bounded(.52-.3*xn+.1*v+seam+rim+dim);zbuf[row][col]=zt+.03;chars[row][col]=PS[int(b*NP)];colors[row][col]=pal[palette_index(b,pal)]
        return
    uxr,uyt,uzt=_rot(fl.u,ca,sa,ct,st);vxr,vyt,vzt=_rot(fl.v,ca,sa,ct,st);axr,ayt,azt=_rot(fl.axis,ca,sa,ct,st)
    m11,m12,m21,m22=uxr*Rx,vxr*Rx,-uyt*Ry,-vyt*Ry;big=max(abs(m11),abs(m12),abs(m21),abs(m22))
    if big<.55:
        cc,rr=int(fx),int(fy)
        if 0<=rr<view_rows and 0<=cc<cols and zt>zbuf[rr][cc] and big>.05:zbuf[rr][cc]=zt;chars[rr][cc]="o";colors[rr][cc]=GREENS[-1]
        return
    det=m11*m22-m12*m21;thr=.55*big
    if abs(det)<thr:det=thr if det>=0 else -thr
    inv=1/det;ex,ey=math.hypot(m11,m12),math.hypot(m21,m22);back=azt<-.08;bl=.20*(axr*LX+ayt*LY+azt*LZ);kz=R*fl.cup*azt
    off=(fl.seed+t*.3+(1-min(g,1))*2.5)*INV_2PI
    kind,cr,base,slope=fl.kind,fl.cr,fl.base,fl.slope;reach,tone,cpal=fl.reach,fl.tone,fl.cpal
    for row in range(max(0,int(fy-ey)-1),min(view_rows,int(fy+ey)+2)):
        sy=row+.5-fy;zrow,crow,clrow=zbuf[row],chars[row],colors[row];shy=-.26*sy/max(.001,ey)
        for col in range(max(0,int(fx-ex)-1),min(cols,int(fx+ex)+2)):
            sx=col+.5-fx;a=(m22*sx-m12*sy)*inv;b2=(m11*sy-m21*sx)*inv;s2=a*a+b2*b2
            if s2>1:continue
            zc=zt+R*(a*uzt+b2*vzt)+kz*(1-s2)
            if zc<=zrow[col]:continue
            s=math.sqrt(s2);u01=math.atan2(b2,a)*INV_2PI+off;ti=min(NTAB-1,int((u01%1)*NTAB));rch=reach[ti]
            if s>rch:continue
            sh=shy-.20*sx/max(.001,ex)
            if back:
                if s<.5:b=bounded(.30+sh+dim*.5);ch,color="%",GREENS[palette_index(b,GREENS)]
                else:b=bounded(.30+sh+dim-(.2 if s>rch-.1 else 0));ch,color=PS[int(b*NP)],pal[palette_index(b,pal)]
            elif kind==ROSE:
                sw=(s*2.4-u01)%1;b=base+sh+bl+dim
                if sw<.22:b-=.30
                elif sw>.82:b+=.16
                if s<.14:b-=.22
                elif s>rch-.10:b-=.28
                b=bounded(b);ch,color=PS[int(b*NP)],pal[palette_index(b,pal)]
            elif s<cr:
                if kind==SUN:chk=(int(s*9)+int(u01%1*23))&1;b=.30+.38*chk+.5*sh+.5*bl+.5*dim;ch="@" if chk else "o"
                else:b=.55+1.5*sh+dim;ch="@" if s<cr*.55 else "o"
                b=bounded(b);color=cpal[palette_index(b,cpal)]
            else:
                b=bounded(base+sh+tone[ti]+bl+dim+slope*(s-.5)-(.25 if s>rch-.10 else 0));ch,color=PS[int(b*NP)],pal[palette_index(b,pal)]
            zrow[col]=zc;crow[col]=ch;clrow[col]=color

def update_particles(hearts,petals,dt):
    for group,pal,count,vmin,vmax in ((hearts,HEART_COLORS,NUM_HEARTS,.03,.08),(petals,PETAL_COLORS,NUM_PETALS,.05,.11)):
        while len(group)<count:group.append([random.random(),random.uniform(0,1.25),random.uniform(vmin,vmax),random.uniform(0,6.28),random.choice(pal)])
        for p in group:
            p[1]-=p[2]*dt
            if p[1]<0:p[0],p[1],p[4]=random.random(),1,random.choice(pal)

def render(scene,t,ang,cols,rows,view_rows,scale,hearts,petals,note_lines):
    chars=[[" "]*cols for _ in range(rows)];colors=[[STARS[0]]*cols for _ in range(rows)];zbuf=[[-1e9]*cols for _ in range(rows)]
    tilt=TILT+.035*math.sin(t*.5);ca,sa=math.cos(ang),math.sin(ang);ct,st=math.cos(tilt),math.sin(tilt);sxs=scale*2;cx=cols/2;cy=1+(TOP_Y-PIVOT_Y)*scale;cam=(ca,sa,ct,st,cx,cy,sxs,scale)
    def plot(col,row,z,ch,color):
        if 0<=row<view_rows and 0<=col<cols and z>zbuf[row][col]:zbuf[row][col]=z;chars[row][col]=ch;colors[row][col]=color
    def project(x,y,z):
        xr=x*ca-z*sa;zr=x*sa+z*ca;yp=y-PIVOT_Y;yt=yp*ct-zr*st;zt=yp*st+zr*ct;f=CAM_DIST/(CAM_DIST-zt)
        return int(cx+xr*f*sxs),int(cy-yt*f*scale),zt
    for x,y,ph,spd in scene.stars:
        tw=math.sin(t*spd+ph)
        if tw>0:plot(int(x*cols),int(y*view_rows),-80,"+" if tw>.93 else "·",STARS[2 if tw>.5 else 0])
    for x,y,_,phase,color in hearts:plot(int((x+.015*math.sin(t*1.2+phase))*cols)%cols,int(y*view_rows),-50,HEART,color)
    for x,y,_,phase,color in petals:plot(int((x+.04*math.sin(t*.9+phase))*cols)%cols,int(y*view_rows),-50,PETAL_CHARS[int(t*2.2+phase*3)%4],color)
    draw_core(cam,zbuf,chars,colors,view_rows,cols)
    for fl in scene.flowers:
        g=ease_out_back((t-fl.delay)/1.1) if INTRO else 1
        if g>.02:raster_flower(fl,g,t,cam,zbuf,chars,colors,view_rows,cols)
    draw_points(scene.pts,cam,zbuf,chars,colors,view_rows,cols)
    draw_points(dynamic_points(t,scene.K),cam,zbuf,chars,colors,view_rows,cols)
    show=1 if not INTRO else min(1,max(0,(t-2.5)/2))
    if show>0:
        for i,(x,y,z,ph) in enumerate(scene.babies):
            if i/len(scene.babies)>show:break
            col,row,zt=project(x,y,z);star=math.sin(t*2+ph)>.6;plot(col,row,zt+.02,"*" if star else "·",STARS[3 if star else 2])
        for x,y,z,ph,speed in scene.sparkles:
            col,row,zt=project(x,y,z);tw=math.sin(t*speed+ph)
            if tw>0:plot(col,row,zt,"*" if tw>.85 else "+" if tw>.4 else "·",STARS[3 if tw>.85 else 2])
        for rad,y0,omega,phase in scene.flies:
            for k,ch in enumerate(("*","+","·","·")):
                a=phase+t*omega-k*.10*(1 if omega>0 else -1);yy=y0+.08*math.sin(t*.9+phase);col,row,zt=project(rad*math.cos(a),yy,rad*math.sin(a));plot(col,row,zt+.1,ch,STARS[3-k])
    shift=int(t*8)
    def write(line,row):
        if row>=rows:return
        off=max(0,(cols-len(line))//2)
        for i,ch in enumerate(line):
            if off+i<cols:chars[row][off+i]=ch;colors[row][off+i]=MSG_COLORS[(i+shift)%len(MSG_COLORS)]
    if TO_NAME:write("for "+TO_NAME,0)
    for i,line in enumerate(note_lines):write(line,view_rows+i)
    if SIGNATURE:write(SIGNATURE,rows-1)
    out=[]
    for rr in range(rows):
        last=None;parts=[]
        for ch,col in zip(chars[rr],colors[rr]):
            if ch!=" " and col!=last:last=col;parts.append("\033[38;2;%d;%d;%dm"%col)
            parts.append(ch)
        out.append("".join(parts))
    return "\033[H"+"\n".join(out)+RESET

class Keys:
    def __init__(self):self.mode=None;self.fd=None;self.old=None
    def __enter__(self):
        try:
            if sys.stdin.isatty():
                if os.name=="nt":self.mode="nt"
                else:
                    import termios,tty
                    self.fd=sys.stdin.fileno();self.old=termios.tcgetattr(self.fd);tty.setcbreak(self.fd);self.mode="posix"
        except Exception:self.mode=None
        return self
    def __exit__(self,*exc):
        if self.mode=="posix":
            try:
                import termios
                termios.tcsetattr(self.fd,termios.TCSADRAIN,self.old)
            except Exception:pass
        return False
    def poll(self):
        out=[]
        try:
            if self.mode=="nt":
                import msvcrt
                while msvcrt.kbhit():
                    ch=msvcrt.getwch()
                    if ch in ("\x00","\xe0"):msvcrt.getwch()
                    else:out.append(ch)
            elif self.mode=="posix":
                import select
                while select.select([self.fd],[],[],0)[0]:
                    data=os.read(self.fd,64)
                    if not data:break
                    out.extend(data.decode("utf-8","ignore"))
        except Exception:pass
        return out

def main():
    if os.name=="nt":os.system("")
    try:sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError,OSError):pass
    scene,scene_density=None,None;hearts,petals=[],[];ang,spin_mul,spin_on=0,1,True;previous_size=None;start=last=time.perf_counter()
    sys.stdout.write("\033[?1049h\033[?25l\033[2J\033[H");sys.stdout.flush()
    try:
        with Keys() as keys:
            while True:
                frame_start=time.perf_counter();dt=min(.1,max(0,frame_start-last));last=frame_start;t=frame_start-start
                for k in keys.poll():
                    if k in ("q","Q","\x03"):raise KeyboardInterrupt
                    if k==" ":spin_on=not spin_on
                    elif k in ("+","="):spin_mul=min(6,spin_mul*1.25)
                    elif k in ("-","_"):spin_mul=max(.1,spin_mul/1.25)
                    elif k.lower()=="r":spin_mul=-spin_mul
                terminal=shutil.get_terminal_size((80,30));cols,rows=max(20,terminal.columns-1),max(12,terminal.lines-1)
                if (cols,rows)!=previous_size:sys.stdout.write("\033[2J\033[H");previous_size=(cols,rows)
                lines=textwrap.wrap(NOTE,width=max(12,cols-4));lines=lines[:max(1,rows-8)];view_rows,scale=layout(cols,rows,len(lines))
                density=round(max(.6,min(1.6,scale/24))*4)/4
                if scene is None or density!=scene_density:scene,scene_density=build_scene(density),density
                if spin_on:ang+=SPIN_SPEED*spin_mul*dt
                update_particles(hearts,petals,dt)
                sys.stdout.write(render(scene,t,ang,cols,rows,view_rows,scale,hearts,petals,lines));sys.stdout.flush()
                time.sleep(max(0,1/FPS-(time.perf_counter()-frame_start)))
    except KeyboardInterrupt:pass
    finally:sys.stdout.write(RESET+"\033[?25h\033[?1049l");sys.stdout.flush()

if __name__=="__main__":
    main()
