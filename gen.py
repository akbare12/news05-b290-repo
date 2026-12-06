from PIL import Image, ImageDraw, ImageFont
import math, os
W=H=1024
NAVY=(8,32,64); NAVY2=(13,52,96); GOLD=(242,183,49); CREAM=(247,240,220); PAPER=(255,252,242)
INK=(22,26,34); RED=(196,42,42); TEAL=(10,84,88); MUT=(96,92,80); WHITE=(255,255,255)
FD="/usr/share/fonts/truetype/dejavu/"
def F(n,s): return ImageFont.truetype(FD+n,s)
SER=lambda s:F("DejaVuSerif-Bold.ttf",s); B=lambda s:F("DejaVuSans-Bold.ttf",s); R=lambda s:F("DejaVuSans.ttf",s)
img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img,"RGBA")
def rr(x,y,x2,y2,r,fill,outline=None,w=1): d.rounded_rectangle([x,y,x2,y2],r,fill=fill,outline=outline,width=w)
def tx(x,y,s,f,fill=INK,anchor="la"): d.text((x,y),s,font=f,fill=fill,anchor=anchor)
def wrap(s,f,mw):
    out=[]; cur=""
    for wd in s.split():
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=f)<=mw: cur=t
        else: out.append(cur); cur=wd
    if cur: out.append(cur)
    return out
def para(x,y,s,f,mw,fill=INK,lh=None,maxl=9):
    lh=lh or f.size+3
    for i,ln in enumerate(wrap(s,f,mw)[:maxl]): tx(x,y+i*lh,ln,f,fill)
    return y+min(len(wrap(s,f,mw)),maxl)*lh
def pill(x,y,s):
    col={"CONFIRMED":(22,128,72),"REPORTED":(184,116,18),"CLAIM":RED,"SCHEDULED":(96,64,168)}.get(s,TEAL)
    w=d.textlength(s,font=B(9))+14; rr(x,y,x+w,y+16,8,col); tx(x+w/2,y+8,s,B(9),WHITE,"ma"); return x+w
def numcirc(x,y,n,r=13,fill=RED):
    d.ellipse([x-r,y-r,x+r,y+r],fill=fill,outline=WHITE,width=2); tx(x,y,str(n),B(13 if n<10 else 11),WHITE,"mm")
# masthead navy
d.rectangle([0,0,W,94],fill=NAVY); d.rectangle([0,94,W,98],fill=GOLD)
tx(16,10,"WORLD BRIEFING",SER(40),WHITE); tx(18,58,"ONE PAGE  •  24 STORIES  •  13 PICTURED",B(12),GOLD)
tx(1008,12,"Saturday",SER(30),GOLD,"ra"); tx(1008,48,"5 December 2026",SER(27),WHITE,"ra")
# ticker gold
d.rectangle([0,98,W,124],fill=GOLD); tx(14,103,"LIVE WIRE ▸",B(14),RED)
tx(118,104,"Kyiv barrage  •  Gambia votes  •  Fujian tunnel fire  •  Hormuz jet down  •  Bitcoin below $50k",B(14),INK)
# KPI 6
kpis=[("123","drones Kyiv + Kaniv"),("4","killed Kyiv / Kaniv"),("26","dead Fujian tunnel"),("1.15M","Gambia voters, 7 cand."),("5 + ~30","Reko Diq dead + hostages"),("1961","first since, scheduled")]
for i,(v,l) in enumerate(kpis):
    x=8+i*169; rr(x,130,x+161,182,8,PAPER,(205,192,158),1); d.rectangle([x,130,x+161,136],fill=[RED,NAVY2,(220,110,30),TEAL,(120,60,150),(90,90,90)][i])
    tx(x+10,139,v,B(23),NAVY); tx(x+10,165,l,B(10),INK)
# hero scenes
def scene_kyiv(x,y,w,h):
    d.rectangle([x,y,x+w,y+h],fill=(18,28,58))
    for i in range(26): d.ellipse([x+8+i*12,y+8+(i*17)%36,x+10+i*12,y+10+(i*17)%36],fill=(255,240,180))
    for i,bh in enumerate([62,88,54,96,70,84,58,92]):
        bx=x+8+i*40; d.rectangle([bx,y+h-bh,bx+32,y+h-22],fill=(32,44,78))
        for r in range(4):
            for c in range(3):
                if (i+r+c)%3: d.rectangle([bx+5+c*9,y+h-bh+8+r*15,bx+9+c*9,y+h-bh+13+r*15],fill=GOLD)
    d.rectangle([x,y+h-22,x+w,y+h],fill=(24,90,120))
    for i in range(7): d.arc([x+14+i*44,y+h-20,x+46+i*44,y+h-4],0,180,fill=(150,210,235),width=2)
    for (dx,dy) in [(70,26),(150,16),(236,34),(292,20)]:
        d.line([x+dx-12,y+dy,x+dx+12,y+dy],fill=WHITE,width=2); d.ellipse([x+dx-4,y+dy-4,x+dx+4,y+dy+4],fill=RED)
        d.line([x+dx,y+dy+5,x+dx-18,y+dy+34],fill=(255,170,80),width=2)
    d.polygon([(x+238,y+h-22),(x+286,y+h-58),(x+318,y+h-22)],fill=(90,110,130))
def scene_gambia(x,y,w,h):
    d.rectangle([x,y,x+w,y+h],fill=(250,214,140)); d.ellipse([x+w-78,y+10,x+w-22,y+66],fill=(245,150,40))
    d.rectangle([x,y+h-34,x+w,y+h],fill=(196,140,74))
    for i,col in enumerate([RED,TEAL,NAVY2]):
        bx=x+30+i*76; d.rounded_rectangle([bx,y+30,bx+58,y+h-26],8,fill=col); d.rectangle([bx+9,y+38,bx+49,y+52],fill=WHITE)
        tx(bx+29,y+39,"VOTE",B(10),INK,"ma")
        for j in range(4): d.ellipse([bx+11+j*11,y+56+(j%2)*6,bx+20+j*11,y+65+(j%2)*6],fill=[GOLD,WHITE,(120,200,255),RED][j])
    for i in range(5):
        px=x+42+i*56; py=y+h-16; d.ellipse([px-6,py-20,px+6,py-8],fill=(92,58,38)); d.rectangle([px-7,py-8,px+7,py+10],fill=[RED,TEAL,GOLD,NAVY2,(150,60,140)][i])
def scene_fujian(x,y,w,h):
    d.rectangle([x,y,x+w,y+h],fill=(70,74,82)); d.polygon([(x,y+h),(x+70,y+18),(x+w-70,y+18),(x+w,y+h)],fill=(96,100,108))
    d.pieslice([x+58,y+22,x+w-58,y+h+70],180,360,fill=(24,24,30)); d.rectangle([x+58,y+72,x+w-58,y+h],fill=(24,24,30))
    d.rectangle([x+104,y+h-52,x+224,y+h-20],fill=(210,120,40)); d.rectangle([x+196,y+h-68,x+238,y+h-20],fill=(180,60,40))
    d.rectangle([x+206,y+h-62,x+230,y+h-44],fill=(170,220,240))
    for cx in (126,214): d.ellipse([x+cx-13,y+h-28,x+cx+13,y+h-2],fill=(20,20,20)); d.ellipse([x+cx-5,y+h-20,x+cx+5,y+h-10],fill=(190,190,190))
    for i in range(9):
        fx=x+120+i*12; fh=14+(i*11)%18
        d.polygon([(fx,y+h-50),(fx+7,y+h-50-fh),(fx+14,y+h-50)],fill=[(240,90,30),GOLD,RED][i%3])
    for i in range(6): d.ellipse([x+104+i*24,y+28+(i%2)*14,x+138+i*24,y+56+(i%2)*14],fill=(150,150,150,170))
heroes=[
 (1,"EUROPE • WAR","Kyiv + Kaniv hit in overnight barrage","123 drones, 25 cruise missiles; 4 killed. Kaniv dam = CLAIM.","Wire reports","CONFIRMED",scene_kyiv,"WHY: grid + dam risk."),
 (2,"AFRICA • ELECTION","Gambia votes; Barrow seeks 3rd term","1.15M voters, 7 candidates; marbles into drums.","Election officials","CONFIRMED",scene_gambia,"WHY: marble ballot test."),
 (3,"ASIA • DISASTER","Fujian tunnel truck fire kills 26","Truck blaze inside a tunnel left 26 dead.","Local authorities","CONFIRMED",scene_fujian,"WHY: tunnel + freight safety."),
]
for i,(n,kick,head,body,src,st,sc,why) in enumerate(heroes):
    x=8+i*339; y=188; w=331; h=212; rr(x,y,x+w,y+h,9,PAPER,(205,192,158),1)
    sc(x+6,y+6,w-12,88); numcirc(x+24,y+24,n,15)
    tx(x+12,y+100,kick,B(10),RED); pill(x+w-96,y+98,st)
    yy=para(x+12,y+116,head,B(20),w-24,NAVY,22,2)
    yy=para(x+12,yy+2,body,R(12),w-24,INK,14,2)
    tx(x+12,y+h-16,why,B(10),TEAL); tx(x+w-12,y+h-16,src,R(10),MUT,"ra")
# map left-middle with pins
mx,my,mw,mh=8,406,310,340
rr(mx,my,mx+mw,my+mh,9,(16,62,78)); tx(mx+12,my+9,"WHERE IT HAPPENED",B(13),GOLD); tx(mx+mw-12,my+9,"pins = story no.",R(10),WHITE,"ra")
# rough continents (map-local polygons)
cont=[[(15,45),(70,25),(105,40),(90,75),(60,85),(45,105),(25,80)],[(62,125),(92,120),(100,160),(82,215),(66,235),(56,175)],[(138,38),(172,28),(188,48),(170,72),(145,70),(132,55)],[(140,82),(182,78),(198,112),(182,175),(158,198),(140,150),(132,110)],[(190,30),(285,22),(300,55),(272,88),(235,92),(205,70),(192,50)],[(238,100),(268,104),(262,132),(240,128)],[(252,165),(295,160),(300,190),(262,198),(248,182)]]
for poly in cont: d.polygon([(mx+a,my+34+b) for a,b in poly],fill=(62,146,120),outline=(120,200,170))
pins=[(1,178,48),(2,138,112),(3,268,82),(4,202,90),(5,52,68),(6,228,92),(7,242,74),(8,114,152),(9,164,64),(10,214,104),(11,240,106),(12,248,42),(13,186,76)]
for n,px,py in pins:
    d.ellipse([mx+px-10,my+34+py-10,mx+px+10,my+34+py+10],fill=GOLD,outline=RED,width=2); tx(mx+px,my+34+py,str(n),B(10),INK,"mm")
for lab,px,py in [("KYIV",158,32),("GAMBIA",120,128),("FUJIAN",272,64),("TEXAS",38,50),("HORMUZ",228,122)]:
    tx(mx+px,my+34+py,lab,B(9),WHITE,"ma")
tx(mx+12,my+mh-24,"Gold pin = pictured story 1–13. Map is schematic.",R(10),WHITE)
# pictured cards 4-13, simple scene thumbs
def thumb(x,y,kind,col):
    d.rounded_rectangle([x,y,x+80,y+52],6,fill=col)
    if kind=="missile":
        d.polygon([(x+14,y+40),(x+58,y+12),(x+66,y+18),(x+28,y+46)],fill=WHITE); d.polygon([(x+58,y+12),(x+70,y+8),(x+66,y+18)],fill=RED)
        d.ellipse([x+8,y+36,x+24,y+50],fill=GOLD)
    elif kind=="jet":
        d.polygon([(x+8,y+34),(x+46,y+18),(x+72,y+26),(x+40,y+34),(x+30,y+46),(x+24,y+34)],fill=WHITE); d.rectangle([x,y+44,x+80,y+52],fill=(40,120,170))
    elif kind=="coin":
        d.ellipse([x+24,y+8,x+58,y+42],fill=GOLD,outline=WHITE,width=2); tx(x+41,y+25,"₿",B(20),INK,"mm")
        d.line([x+6,y+14,x+22,y+24,x+58,y+44,x+74,y+46],fill=RED,width=3)
    elif kind=="tanker":
        d.polygon([(x+8,y+36),(x+72,y+36),(x+62,y+47),(x+18,y+47)],fill=INK); d.rectangle([x+30,y+24,x+52,y+36],fill=WHITE)
        d.polygon([(x+40,y+24),(x+48,y+6),(x+56,y+24)],fill=(240,110,30)); d.rectangle([x,y+47,x+80,y+52],fill=(40,120,170))
    elif kind=="power":
        for px in (22,56):
            d.line([x+px,y+48,x+px+8,y+10],fill=WHITE,width=3); d.line([x+px+16,y+48,x+px+8,y+10],fill=WHITE,width=3)
        d.line([x+6,y+16,x+74,y+12],fill=GOLD,width=2); tx(x+40,y+34,"✕",B(18),RED,"mm")
    elif kind=="mine":
        d.polygon([(x+6,y+48),(x+34,y+12),(x+54,y+30),(x+66,y+16),(x+76,y+48)],fill=(90,70,54)); d.rectangle([x+32,y+32,x+50,y+48],fill=INK)
    elif kind=="forum":
        d.ellipse([x+30,y+8,x+50,y+28],fill=(240,200,160)); d.rectangle([x+22,y+30,x+58,y+48],fill=NAVY2); d.line([x+56,y+34,x+68,y+18],fill=WHITE,width=3); d.ellipse([x+64,y+12,x+74,y+22],fill=RED)
    elif kind=="blast":
        for a in range(8):
            ang=a*math.pi/4; d.line([x+40,y+26,x+40+26*math.cos(ang),y+26+20*math.sin(ang)],fill=GOLD,width=4)
        d.ellipse([x+30,y+16,x+50,y+36],fill=RED)
    elif kind=="flag":
        for i,c in enumerate([RED,GOLD,TEAL]):
            fx=x+14+i*22; d.line([fx,y+48,fx,y+12],fill=WHITE,width=2); d.rectangle([fx,y+12,fx+17,y+24],fill=c)
    else: # scales / fort
        d.line([x+40,y+10,x+40,y+42],fill=WHITE,width=3); d.line([x+14,y+16,x+66,y+16],fill=WHITE,width=3)
        d.polygon([(x+6,y+30),(x+22,y+30),(x+14,y+18)],fill=GOLD); d.polygon([(x+58,y+30),(x+74,y+30),(x+66,y+18)],fill=GOLD)
        d.rectangle([x+24,y+44,x+56,y+48],fill=WHITE)
cards=[
 (4,"MIDDLE EAST • DEFENCE","Missile downed over Riyadh","3rd night of attacks; Farasan pier hit, limited damage.","Officials","REPORTED","missile",(44,58,96)),
 (5,"USA • MILITARY JUSTICE","Fort Hood: scheduled","Hasan firing squad 1pm CST; first since 1961; 13 killed in 2009.","US Army","SCHEDULED","scales",(74,64,52)),
 (6,"GULF • AVIATION","US F-16 down near Hormuz","Off Oman; pilot rescued by drone boat. Cause disputed.","US officials","CLAIM","jet",(28,92,128)),
 (7,"ASIA • SECURITY","Reko Diq mine attack","5 killed, ~24–30 hostages incl. foreigners; 950+ secured.","Local officials","REPORTED","mine",(110,82,54)),
 (8,"MARKETS • CRYPTO","Bitcoin below $50k","~$41–45k intraday range; quantum / AI encryption fears cited.","Market data","REPORTED","coin",(52,44,84)),
 (9,"EUROPE • ENERGY","Ukraine all-day power cuts","Nationwide cuts follow fresh strikes on the power grid.","Grid operator","CONFIRMED","power",(30,36,58)),
 (10,"MIDDLE EAST • DIPLOMACY","Doha Forum opens","Iran / US stalemate in focus as Araghchi addresses forum.","Forum wire","REPORTED","forum",(96,54,88)),
 (11,"GULF • SHIPPING","Tankers hit off Fujairah","Tankers hit / on fire off Fujairah, UAE, near Hormuz.","Maritime reports","REPORTED","tanker",(24,78,96)),
 (12,"EUROPE • INCIDENT","Sarov explosion: 5 dead","Blast reported 4–5 Dec; radiation levels said normal.","Local reports","REPORTED","blast",(84,44,44)),
 (13,"MIDDLE EAST • POLITICS","Hezbollah protests","Qassem launches protest campaign amid tensions.","Party statement","REPORTED","flag",(44,84,60)),
]
for i,(n,kick,head,body,src,st,kind,col) in enumerate(cards):
    x=326+(i%2)*348; y=406+(i//2)*68; w=342; h=64
    rr(x,y,x+w,y+h,8,PAPER,(205,192,158),1); thumb(x+6,y+6,kind,col); numcirc(x+18,y+18,n,11)
    tx(x+94,y+5,kick,B(9),RED); pill(x+w-104,y+4,st)
    tx(x+94,y+21,head,B(15),NAVY)
    para(x+94,y+40,body+" · "+src,R(11),w-102,INK,12,2)
# bottom-left DATE CHECK (2 lines) + legend
rr(8,752,318,884,9,(255,244,214),(220,170,60),2)
tx(20,760,"⚠ DATE CHECK",B(16),RED)
para(20,784,"Bolton, US jobs and Tunisia deaths are 4 Dec finals — kept out of today's leads.",B(12),286,INK,15,3)
para(20,832,"Hormuz cause + Kaniv dam = CLAIM, not settled fact.",B(12),286,INK,15,3)
rr(8,890,318,970,9,PAPER,(205,192,158),1)
tx(20,897,"HOW TO READ",B(12),NAVY)
para(20,916,"Pill = status. Number = map pin (1–13 pictured). Source under each story. Also = 14–24.",R(11),286,INK,14,4)
# ALSO dark bottom-right, 14-24
also=[
 (14,"Waltz named WH press secretary","White House","REPORTED"),
 (15,"Artex hack claim; China denies","Cyber reports","CLAIM"),
 (16,"Farasan pier hit, limited damage","Officials","REPORTED"),
 (17,"Kaniv dam claim; traffic closed","Local reports","CLAIM"),
 (18,"Drone boat rescued F-16 pilot","US officials","REPORTED"),
 (19,"Gambia: 7 cand., marble vote","Election officials","CONFIRMED"),
 (20,"950+ secured at Reko Diq","Local officials","REPORTED"),
 (21,"Bolton 6 months — 4 Dec final","Court reports","REPORTED"),
 (22,"US jobs −6,000 Nov — 4 Dec","Labour data","REPORTED"),
 (23,"Tunisia migrants 23 dead — 4 Dec","Local reports","REPORTED"),
 (24,"Sarov radiation said normal","Local reports","REPORTED"),
]
rr(326,752,1016,970,9,(18,24,40))
tx(340,760,"ALSO TODAY  •  14–24",B(16),GOLD); tx(1002,762,"numbered • sourced • status pill",R(10),WHITE,"ra")
for i,(n,head,src,st) in enumerate(also):
    x=340+(i%2)*342; y=788+(i//2)*30
    numcirc(x+11,y+11,n,11,TEAL)
    tx(x+28,y,head,B(12),WHITE)
    tx(x+28,y+16,src,R(9),(180,190,205))
    pill(x+332-(d.textlength(st,font=B(9))+14),y+2,st)
# footer
d.rectangle([0,976,W,1024],fill=NAVY)
tx(14,984,"Saturday 5 December 2026  •  Statuses as reported at press time; CLAIM = disputed / unverified.",B(12),WHITE)
tx(14,1004,"Sources named per story. Figures: KPI strip = pool figures. Scheduled ≠ carried out (Fort Hood).",R(11),GOLD)
tx(1010,992,"24 / 13",SER(20),GOLD,"ra")
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out); print(out,img.size)
