"""Mặt trống đồng: vẽ bản đồ độ cao, sinh màu đồng và pháp tuyến"""
import cairocffi as C,numpy as np,cv2,math,sys
N=2048;H=N/2;pi=math.pi
def surf():
    s=C.ImageSurface(C.FORMAT_A8,N,N);c=C.Context(s);c.translate(H,H);c.scale(H,H);return s,c
def arr(s):
    s.flush();return np.frombuffer(s.get_data(),np.uint8).reshape(N,s.get_stride())[:,:N].copy()
s,c=surf()
def on():c.set_operator(C.OPERATOR_OVER);c.set_source_rgba(1,1,1,1)
def off():c.set_operator(C.OPERATOR_CLEAR)
def ringf(r0,r1):c.new_path();c.arc(0,0,r1,0,2*pi);c.arc_negative(0,0,r0,2*pi,0);c.fill()
def circ(r,w):c.new_path();c.set_line_width(w);c.arc(0,0,r,0,2*pi);c.stroke()
def at(a,r,f,sc=1.,flip=1):
    # khung cục bộ: x theo chiều kim ngược, y ra ngoài
    c.save();c.rotate(a);c.translate(0,-r);c.scale(sc*flip,-sc);f();c.restore()
def poly(*p):
    c.new_path();c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path();c.fill()
def line(w,*p):
    c.new_path();c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.stroke()
def dot(x,y,r):c.new_path();c.arc(x,y,r,0,2*pi);c.fill()
def blob(*b):
    c.new_path();c.move_to(*b[0]);i=1
    while i+2<len(b)+0:c.curve_to(*b[i],*b[i+1],*b[i+2]);i+=3
    c.close_path();c.fill()
# ---- nền: mặt trên nổi, dải hoa văn chìm
on();ringf(0,1.0)
def band(r0,r1):off();ringf(r0,r1);on()
def saw(r0,r1,n,out=1):
    for j in range(n):
        a=2*pi*j/n;w=pi/n*.86;b,t=(r0,r1) if out else (r1,r0)
        c.new_path();c.move_to(b*math.cos(a-w),b*math.sin(a-w));c.line_to(t*math.cos(a),t*math.sin(a));c.line_to(b*math.cos(a+w),b*math.sin(a+w));c.close_path();c.fill()
def tang(r,rr,n):
    # vòng tròn chấm giữa nối nhau bằng tiếp tuyến
    for j in range(n):
        a=2*pi*j/n;x,y=r*math.cos(a),r*math.sin(a);c.new_path();c.set_line_width(rr*.30);c.arc(x,y,rr,0,2*pi);c.stroke();dot(x,y,rr*.32)
        a2=a+2*pi/n;c.new_path();c.set_line_width(rr*.28);c.move_to((r+rr)*math.cos(a+.3*rr/r),(r+rr)*math.sin(a+.3*rr/r));c.line_to((r-rr)*math.cos(a2-.3*rr/r),(r-rr)*math.sin(a2-.3*rr/r));c.stroke()
def dots(r,rr,n):
    for j in range(n):a=2*pi*j/n;dot(r*math.cos(a),r*math.sin(a),rr)
def ticks(r0,r1,n,w):
    for j in range(n):a=2*pi*j/n;line(w,(r0*math.cos(a),r0*math.sin(a)),(r1*math.cos(a),r1*math.sin(a)))
# vành ngoài: răng cưa, chấm, vòng tròn tiếp tuyến, chấm, răng cưa
band(.742,.915)
saw(.915,.893,190,1);circ(.888,.0035);dots(.8795,.0036,300);circ(.871,.0035);tang(.856,.0088,132);circ(.841,.0035);tang(.826,.0088,128);circ(.811,.0035);dots(.8025,.0036,272);circ(.794,.0035);saw(.768,.790,172,1);circ(.764,.003);ticks(.746,.759,240,.0042)
# ---- vành chim bay
band(.612,.734)
def flybird():
    # chim Lạc bay: mỏ dài, mào, cánh xoè tam giác, đuôi quạt, chân duỗi
    blob((-.052,.004),(-.030,.017),(.010,.018),(.036,.010),(.050,.013),(.054,.017),(.060,.016),(.056,.004),(.040,-.004),(.030,-.008),(0,-.014),(-.034,-.010),(-.052,.004))
    line(.0062,(.050,.0115),(.072,.0125),(.112,.0020));line(.0040,(.060,.016),(.040,.034),(.008,.041),(-.030,.036))
    poly((.020,.008),(-.004,.052),(-.034,.050),(-.018,.006));poly((.018,-.004),(-.002,-.050),(-.032,-.050),(-.018,-.004))
    poly((-.044,.008),(-.100,.026),(-.118,.010),(-.114,-.012),(-.096,-.022),(-.044,-.004))
    off()
    for k in(-1,1):
        for i in range(3):line(.0022,(.006-i*.008,k*.014),(-.010-i*.008,k*.047))
    for y in(-.012,-.004,.004,.012):line(.0024,(-.060,y*.6),(-.114,y*1.15))
    dot(.053,.0125,.0022);line(.0020,(-.034,.003),(.030,.005));on()
def perch(v=0):
    # chim đậu quay đầu
    blob((-.022,.000),(-.026,.020),(.004,.030),(.018,.014),(.022,.006),(.012,-.014),(-.004,-.014),(-.014,-.014),(-.020,-.010),(-.022,.000))
    line(.0072,(.012,.016),(.020,.030),(.016,.038));line(.0044,(.017,.038),(.034+.004*v,.034),(.046,.026));poly((-.014,.004),(-.050,-.006),(-.046,-.020),(-.010,-.010));line(.0036,(-.002,-.012),(-.002,-.036),(.008,-.037));line(.0036,(.007,-.012),(.009,-.036),(.019,-.037));line(.003,(.014,.042),(-.004,.050))
    off();dot(.0175,.0375,.0018);line(.0022,(-.012,.004),(.010,.008));line(.0022,(-.030,-.006),(-.044,-.013));on()
for j in range(18):
    a=2*pi*j/18;at(a,.673,flybird,1.02);at(a+pi/18*1.12,.676,lambda:perch(j%2),.92)
# ---- dải ngăn
def small(r0,r1,n):
    band(r0,r1);w=r1-r0;circ(r0+w*.17,.0032);circ(r1-w*.17,.0032);tang((r0+r1)/2,w*.215,n)
small(.568,.606,118)
# ---- vành hươu và chim
band(.478,.562)
def deer(m=1):
    blob((-.030,.006),(-.030,.018),(-.010,.016),(.012,.015),(.026,.018),(.030,.008),(.024,.000),(.010,-.004),(-.010,-.004),(-.026,-.006),(-.030,-.002),(-.030,.006))
    line(.0078,(.022,.012),(.034,.026));poly((.030,.030),(.050,.023),(.048,.018),(.032,.020));line(.0030,(-.030,.012),(-.038,.004))
    if m:line(.0030,(.034,.028),(.028,.042),(.016,.048));line(.0026,(.029,.040),(.036,.050));line(.0026,(.037,.028),(.046,.040),(.043,.050))
    for x,q in((-.026,-.004),(-.017,.004),(.014,-.003),(.023,.005)):line(.0040,(x,.000),(x+q,-.018),(x+q*.2,-.036))
    off();[dot(-.018+i*.012,.0065,.0019) for i in range(4)];on()
def duck():
    blob((-.030,.004),(-.020,.020),(.006,.018),(.018,.010),(.026,.004),(.016,-.014),(-.004,-.014),(-.016,-.014),(-.028,-.006),(-.030,.004));line(.0070,(.014,.010),(.026,.024));poly((.022,.030),(.048,.020),(.026,.017));poly((-.026,.008),(-.046,.016),(-.044,-.002),(-.026,-.002));poly((.004,.010),(-.018,.036),(-.024,.032),(-.012,.004));line(.0036,(0,-.012),(-.004,-.032),(.008,-.033))
    off();line(.0020,(-.018,.002),(.010,.004));dot(.027,.0245,.0017);on()
for h in(0,1):
    for i in range(10):at(h*pi+(i+.5)*pi/18,.519,lambda:deer(i%2==0),.80)
    for i in range(8):at(h*pi+(i+10.5)*pi/18,.519,duck,.92)
small(.440,.472,96)
# ---- vành người, nhà sàn, giã gạo, đánh trống
band(.312,.434)
def man(feather=1,arm=0):
    # vũ công đội mũ lông chim, váy xẻ, tay cầm vũ khí
    dot(0,.018,.0062);blob((-.006,.013),(-.011,-.006),(-.008,-.010),(-.007,-.016),(.007,-.016),(.008,-.010),(.010,-.004),(.007,.013),(-.006,.013));poly((-.007,-.012),(.007,-.012),(.019,-.034),(.007,-.030),(.000,-.040),(-.007,-.030),(-.018,-.036))
    if feather:
        for t in(-.55,-.2,.15,.5):line(.0040,(0,.022),(math.sin(t)*.030-.002,.022+math.cos(t)*.030))
    line(.0038,(-.002,.002),(-.004,-.050),(.005,-.051));line(.0038,(.004,-.030),(.011,-.050),(.019,-.050));line(.0040,(.006,.010),(.021,.004),(.027,.017))
    if arm==0:line(.0028,(.027,-.030),(.029,.052));poly((.025,.044),(.0295,.060),(.034,.044))
    elif arm==1:line(.0040,(-.006,.010),(-.021,.002),(-.027,.014));poly((.022,.014),(.040,.028),(.036,.038),(.024,.022))
    else:line(.0040,(-.006,.010),(-.018,.016),(-.026,.030));dot(.028,.020,.0056)
def house():
    # nhà sàn mái cong hình thuyền, hai đầu chim, cột và người trong nhà
    c.new_path();c.move_to(-.100,.036);c.curve_to(-.060,.052,-.040,.050,0,.049);c.curve_to(.040,.050,.060,.052,.100,.036);c.curve_to(.076,.016,.070,.002,.066,-.012);c.line_to(-.066,-.012);c.curve_to(-.070,.002,-.076,.016,-.100,.036);c.fill()
    line(.0040,(-.100,.036),(-.112,.047),(-.122,.040));line(.0040,(.100,.036),(.112,.047),(.122,.040))
    off();[line(.0026,(-.056+i*.016,-.010),(-.064+i*.018,.036)) for i in range(8)];poly((-.022,-.012),(-.022,.022),(.022,.022),(.022,-.012));on()
    dot(-.009,.010,.0056);dot(.009,.010,.0056);poly((-.017,-.011),(-.009,.006),(-.002,-.011));poly((.002,-.011),(.009,.006),(.017,-.011))
    poly((-.070,-.016),(.070,-.016),(.070,-.022),(-.070,-.022))
    for x in(-.062,-.040,.040,.062):line(.0052,(x,-.018),(x,-.054))
    for x in(-.022,0,.022):blob((x-.007,-.034),(x-.009,-.024),(x+.009,-.024),(x+.007,-.034),(x+.012,-.046),(x+.010,-.054),(x,-.054),(x-.010,-.054),(x-.012,-.046),(x-.007,-.034))
    c.save();c.translate(0,.055);c.scale(.62,.55);perch();c.restore()
def drums():
    poly((-.056,-.012),(.056,-.012),(.056,-.017),(-.056,-.017))
    for x in(-.038,-.013,.013,.038):
        dot(x,.018,.0054);poly((x-.006,.012),(x+.006,.012),(x+.007,-.012),(x-.007,-.012));line(.0034,(x+.004,.008),(x+.013,-.002));line(.0030,(x+.010,.022),(x+.010,-.032))
        blob((x-.008,-.028),(x-.011,-.022),(x+.011,-.022),(x+.008,-.028),(x+.006,-.040),(x+.011,-.048),(x+.011,-.053),(x,-.053),(x-.011,-.053),(x-.011,-.048),(x-.008,-.028))
    for x in(-.052,.052):line(.0044,(x,-.014),(x,-.053))
def pound():
    for x,k in((-.022,1),(.022,-1)):dot(x,.014,.0058);poly((x-.007,.008),(x+.007,.008),(x+.013,-.030),(x-.013,-.030));line(.0036,(x,.004),(x+k*.017,.008));line(.0036,(x-.004,-.028),(x-.004,-.052));line(.0036,(x+.005,-.028),(x+.006,-.052));[line(.0034,(x,.018),(x-k*d,.036)) for d in(.002,.012,.020)]
    line(.0038,(-.005,-.020),(.006,.044));line(.0038,(.006,-.020),(-.004,.044));blob((-.010,-.030),(-.012,-.022),(.012,-.022),(.010,-.030),(.003,-.040),(.013,-.048),(.013,-.053),(0,-.053),(-.013,-.053),(-.013,-.048),(-.010,-.030))
for h in(0,1):
    b=h*pi;at(b,.374,house,1.0)
    for i in range(6):at(b+.375+i*.160,.373,lambda:man(1,i%3),1.06)
    at(b+1.44,.374,pound,1.0);at(b+1.80,.374,drums,1.0);at(b+2.21,.374,house,.82)
    for i in range(3):at(b+2.50+i*.150,.373,lambda:man(1,(i+1)%3),1.0)
# ---- vành trong: chấm, hồi văn gãy khúc, vòng tiếp tuyến
band(.196,.306);circ(.301,.0032);dots(.2945,.0030,130);circ(.288,.0030)
n=58
for j in range(n):
    a=2*pi*j/n
    def z_():line(.0042,(-.0105,-.0080),(-.0030,-.0080),(-.0030,.0080),(.0125,.0080));line(.0042,(-.0105,.0010),(-.0105,.0080))
    at(a,.2705,z_,1.)
circ(.253,.0030);tang(.2405,.0070,56);circ(.228,.0030);dots(.2215,.0028,104);circ(.2145,.0030);saw(.199,.211,84,1)
# ---- ngôi sao 14 cánh, giữa hai cánh là hình chữ V lồng và mắt lông công
RS=.186;off();ringf(0,.190);on();ng=14
for j in range(ng):
    a=2*pi*(j+.5)/ng
    def v_():
        for i in range(6):
            y=.082+i*.0125;w=y*math.tan(pi/ng)*.98;line(.0030,(-w*(.30+.13*i),y+.0135),(0,y),(w*(.30+.13*i),y+.0135))
        off();dot(0,.150,.0140);on()
        for k in(-1,1):
            c.save();c.translate(k*.0062,.150);c.rotate(-k*.38);c.scale(.62,1.);dot(0,.002,.0098);c.restore();
        dot(0,.1355,.0032);[dot(k*.021,.174,.0030) for k in(-1,1)];[dot(k*.0085,.176,.0028) for k in(-1,1)]
    at(a,0,v_)
star=surf()
def drawstar(c_,gr):
    c_.new_path()
    for j in range(ng):
        a=2*pi*j/ng;b=a+pi/ng;c_.line_to(RS*gr*math.sin(a),-RS*gr*math.cos(a));c_.line_to(.071*gr*math.sin(b),-.071*gr*math.cos(b))
    c_.close_path();c_.fill()
off();c.save();drawstar(c,1.05);c.restore();on();drawstar(c,.985)
m=arr(s).astype(np.float32)/255
# ---- độ cao: mép vát mềm, sao và gờ vành cao hơn
g=lambda x,q:cv2.GaussianBlur(x,(0,0),q)
yy,xx=np.mgrid[0:N,0:N].astype(np.float32);xx=(xx-H+.5)/H;yy=(yy-H+.5)/H;R=np.sqrt(xx*xx+yy*yy);TH=np.arctan2(xx,-yy)
h=(g(m,1.1)*.55+g(m,2.6)*.45)*1.0
sa=np.abs(((TH/(2*pi)*ng+.5)%1)-.5)*2;ray=np.clip(1-R/RS,0,1);h+=np.where(R<RS,1,0)*g((m*(1-sa)*.55*np.clip(R/.05,0,1)).astype(np.float32),1.5)
h+=.9*np.clip((R-.925)/.02,0,1)*(1-np.clip((R-.975)/.025,0,1)**2)
rng=np.random.default_rng(4);f=lambda k:cv2.resize(rng.normal(size=(k,k)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)
cast=f(18)*.5+f(60)*.3+f(240)*.2;grain=g(rng.normal(size=(N,N)).astype(np.float32),.8)
h+=cast*.05+grain*.018
# ---- pháp tuyến
K=5.2;gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*K;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*K;nz=1/np.sqrt(gx*gx+gy*gy+1);nm=np.stack([-gx*nz,gy*nz,nz],-1)
nmu=np.clip(nm*.5+.5,0,1)
# ---- màu: phần nổi đồng đỏ sáng, khe chìm lên nước sẫm
ao=np.clip(g(m,7)-m*.35,0,1);lift=np.clip(h,0,1.4)
hi=np.array([214,132,78],np.float32);lo=np.array([58,30,18],np.float32);gd=np.array([244,176,112],np.float32)
t=np.clip(g(m,1.0),0,1)[...,None];fb=g(sum(((R>a)&(R<b)).astype(np.float32) for a,b in((.612,.734),(.478,.562),(.312,.434))),1.5)[...,None];rimd=np.clip((g(m,9)*2.6+g(m,4)*1.2),0,1)[...,None];md=np.array([176,104,60],np.float32);lo2=lo*(1-fb)+(md*(1-rimd)+lo*rimd)*fb;col=lo2*(1-t)+hi*t;edge=np.clip(np.abs(gx)+np.abs(gy),0,1)[...,None];col=col*(1-edge*.30*t)+gd*(edge*.30*t)
cav=np.clip(g(h,5)-h,0,1)[...,None];col*=1-.55*cav;col*=1+cast[...,None]*.07+grain[...,None]*.05
pat=np.clip((f(30)*.6+f(110)*.4)*.9-.35,0,1)[...,None]*(1-t)*.45*(1-fb*.7);col=col*(1-pat)+np.array([52,74,58],np.float32)*pat
c_l=np.clip((.055-R)/.03,0,1)[...,None];col=col*(1-c_l*.10)
col=np.clip(col,0,255);al=(np.clip((1-R)*H,0,1)*255).astype(np.uint8)
if len(sys.argv)>1:
    l=np.array([-.45,.55,.70]);l/=np.linalg.norm(l);d=np.clip(nm@l,0,1);sp=np.clip(nm@(l+[0,0,1])/np.linalg.norm(l+[0,0,1]),0,1)**28;im=col*(.25+.95*d[...,None])+sp[...,None]*np.array([255,200,150])*.35*(.3+.7*t);cv2.imwrite('prev.jpg',np.clip(im,0,255)[...,::-1].astype(np.uint8),[1,90])
cv2.imwrite('drum.webp',col[...,::-1].astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,84]);cv2.imwrite('drum-n.webp',cv2.resize((nmu*255).astype(np.float32),(1536,1536),interpolation=cv2.INTER_AREA)[...,::-1].astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,86])

# ---- thân trống: dải quấn quanh, v từ đáy lên miệng
W,HT=2048,1024
s=C.ImageSurface(C.FORMAT_A8,W,HT);c=C.Context(s);c.translate(0,HT);c.scale(W,-W);U=1/W;VH=HT/W
on();c.rectangle(0,0,1,VH);c.fill()
def fl(y0,y1):off();c.rectangle(0,y0,1,y1-y0);c.fill();on()
def hl(y,w=.0022):c.rectangle(0,y-w/2,1,w);c.fill()
def tg(y,rr,n):
    for j in range(n+1):
        x=j/n;c.new_path();c.set_line_width(rr*.30);c.arc(x,y,rr,0,2*pi);c.stroke();dot(x,y,rr*.32);line(rr*.28,(x+rr*.3,y+rr),(x+1/n-rr*.3,y-rr))
def sw(y0,y1,n):
    for j in range(n):poly(((j+.06)/n,y0),((j+.5)/n,y1),((j+.94)/n,y0))
def geo(y0,y1):
    h_=y1-y0;fl(y0,y1);sw(y0,y0+h_*.18,150);hl(y0+h_*.24);tg(y0+h_*.42,h_*.105,84);hl(y0+h_*.55);tg(y0+h_*.68,h_*.105,84);hl(y0+h_*.80);sw(y1,y1-h_*.16,150)
geo(.030,.085);geo(.155,.200);geo(.395,.450)
# thuyền chiến quanh tang trống
fl(.300,.388)
def boat():
    c.new_path();c.move_to(-.105,.030);c.curve_to(-.085,-.012,-.050,-.020,0,-.020);c.curve_to(.050,-.020,.085,-.012,.108,.034);c.curve_to(.085,.006,.050,-.004,0,-.004);c.curve_to(-.050,-.004,-.082,.004,-.105,.030);c.fill()
    line(.004,(-.105,.030),(-.115,.040),(-.108,.046));poly((.104,.030),(.124,.040),(.112,.046));off();[line(.0014,(-.070+i*.012,-.012),(-.066+i*.012,-.007)) for i in range(12)];on()
    for i in range(6):c.save();c.translate(-.070+i*.027,.034);c.scale(.72,.72);man(1,i%3);c.restore()
for j in range(6):c.save();c.translate((j+.5)/6,.330);c.scale(.62,.80);boat();c.restore()
# lưng trống: ô dọc có vũ sĩ
fl(.206,.292)
for j in range(12):
    x=j/12;[line(.0018,(x+d,.208),(x+d,.290)) for d in(.004,.020)];[dot(x+.012,.214+i*.0085,.0026) for i in range(9)];c.save();c.translate(x+.052,.256);c.scale(.80,.80);man(1,j%3);c.restore()
s.flush();m=np.frombuffer(s.get_data(),np.uint8).reshape(HT,s.get_stride())[:,:W].astype(np.float32)/255
fw=lambda k,q:cv2.resize(rng.normal(size=(k,q)).astype(np.float32),(W,HT),interpolation=cv2.INTER_CUBIC)
h=g(m,1.1)*.55+g(m,2.6)*.45+fw(20,40)*.05;gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*K;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*K;nz=1/np.sqrt(gx*gx+gy*gy+1);nm=np.stack([-gx*nz,gy*nz,nz],-1)*.5+.5
t=np.clip(g(m,1.),0,1)[...,None];col=lo*(1-t)+hi*t;e=np.clip(np.abs(gx)+np.abs(gy),0,1)[...,None];col=col*(1-e*.3*t)+gd*(e*.3*t);col*=1-.5*np.clip(g(h,5)-h,0,1)[...,None];col*=1+fw(12,24)[...,None]*.10
pt=np.clip(fw(16,40)*.8-.35,0,1)[...,None]*(1-t)*.5;col=np.clip(col*(1-pt)+np.array([52,74,58],np.float32)*pt,0,255)
cv2.imwrite('drumb.webp',col[...,::-1].astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,82]);cv2.imwrite('drumb-n.webp',(nm*255)[...,::-1].astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,84])
