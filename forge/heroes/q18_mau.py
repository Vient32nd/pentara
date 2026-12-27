"""TỆP MẪU: chép thành qNN.py mới (NN chưa dùng), đổi id 'mau' và mọi thứ bên dưới. Đừng đưa tướng 'mau' vào game.
Hệ trục: +y lên trên, +z phía trước mặt, +x bên tay TRÁI của tướng. Đơn vị mét. c.Lv có các mốc cao: 'sh' vai, 'chest' ngực."""
from q13 import *
import q12 as _q;_q.HERO12={}

def f_mau(c):
    # 1. quần áo nền: áo lót + áo khoác dài, thắt lưng, tà giáp hai bên
    suit(c,'white','coat',y1=.00,vest='vest',fl=.50,cuff='leather');blt(c,'leather',h=.05);tas(c,((42,.24),(74,.26)))
    # 2. giáp vai và tay chân (claw=0: ngón tròn, thigh=True: có giáp đùi)
    pads(c,1.10,2,'metal',(0,),'gold',L=.11);limbs(c,'metal','leather',claw=.0,heel=.026,thigh=True)
    # 3. áo choàng và cổ áo
    cp(c,'coat','lining',y1=.02,a0=80,flare=.74);col(c,'coat','lining',.16,52,.10)
    # 4. tóc: (gốc, thân, ngọn). L dài, up dựng lên, back hất sau, sp độ tỏa, bang kiểu mái (SIDE, curtain(), fringe(), None)
    hM(c,('#2a0d10','#7a1f24','#ff9a7a'),L=.17,w=.0160,grav=.06,wave=.010,line='peak',up=1.05,back=-.55,bk=-.15,sp=.60,bang=SIDE)
    # 5. vũ khí: gốc tọa độ là chỗ nắm tay, lưỡi chạy theo +y. W là tên nút, '@weapon' tay phải, '@weapon2' tay trái
    W='@weapon';c.P+=[tube(np.array([[0,-.13,0],[0,0,0],[0,.10,0]]),.0145,'leather',raw_=True,k=12,w=W),ball(A(0,-.15,0),.021,'gem',W,16)]
    c.P+=[sp([A(k*.01,.110,0),A(k*.080,.108,0),A(k*.130,.150,0)],.024,.014,'gold',W,n=14) for k in(1,-1)]+gem(A(0,.120,.018),A(0,0,1),A(0,1,0),.018,.024,'gem','gold','rhomb',w=W)
    c.P.append(blade_(A(0,.120,0),A(0,1,0),.98,.044,.0105,'steel',W));c.P.append(tube(np.array([[0,.17+.05*i,.0085] for i in range(15)]),.0036,'glow',raw_=True,k=5,w=W,taper=lambda t:np.interp(t,[0,.2,1],[.6,1,.1])));wpn(c,'R',False)
    # 6. đồ bay quanh người: chiêu trong game lấy lại bằng P12(f,'orb0',...)
    orbs(c,3,lambda W,i:[sp([[0,-.10,0],[.02,0,0],[0,.11,0]],.040,.012,'gem',W,'gold',n=9,prof=PR([0,.4,1],[.1,1,0]))],r=.95,y=1.15,sp_=.40,tilt=.20)

# Z(id, giới tính 'M'/'F', 3 màu đèn, màu chính, màu phụ, hình mặt, trang điểm và mắt, màu da, chất liệu, vải hoa văn, hàm dựng, chiều cao và tỉ lệ)
Z('mau','M',('#fff4ec','#ff7a5a','#5a8aff'),'#ff7a4a','#ffd8b0',
  dict(eyeh=.78,browang=.26,browth=1.0,tilt=.009,low=1.02),
  dict(iris='#ff8a3a',iris2='#fff0d0',brow='#3a1214',line='#14080a',lips='#a8685c',shad=.5,shadow='#6a2a24',blush=.05,contour=.62,emit=2.6),'#ecccb8',
  dict(main='#3a2024',mainm=.94,mainr=.20,coat=.9,gold='#e8b878',goldr=.15,suit='#120c0e',cloth='#241418',lining='#c8402a',gem='#ff5a3a',gemk=2.6,glow='#ffd0a8',boot='#241618',glove='#1a1012',leather='#3a2020',steel='#f0e8ea',white=SM('#f2ece6',.6,sheen=.4)),
  [('coat',('#4a1a20','#2c0f14','#160709'),'#e8b878','dia',dict(n=(7,10),k=.45,sheen=.8)),('vest',('#a03a26','#5a1c14'),'#ffd8a8','dia',dict(n=(16,22),k=.5))],
  f_mau,hh=1.91,uni=1.10,shoulder=1.23,armT=1.06,chestx=1.05,curlR=64,curlL=34)
for k_ in _q.HERO12:open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q18_mau import *\nfrom q18_mau import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
