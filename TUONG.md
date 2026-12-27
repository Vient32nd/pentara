# Dựng một tướng mới, từ ý tưởng tới khi lên web

Đọc hết trước khi làm. Mọi lệnh chạy trong thư mục gốc dự án, bằng Python 3.13. Đường dẫn `/home/claude`, `/tmp` trong script được `pt.py` tự đổi, đừng sửa và đừng chạy thẳng script.

## 0. Hình ảnh trong game từ đâu ra
Không có họa sĩ hay ảnh AI. Tất cả sinh ra từ mã:

| Thứ cần có | Nguồn | Công cụ | Kết quả |
|---|---|---|---|
| Mô hình 3D | mã Python trong `forge/heroes/qNN.py` ghép quần áo, giáp, tóc, vũ khí lên thân người gốc | Blender dạng thư viện (`bpy`), Cycles chạy CPU chỉ để xem thử | `forge/hero/<id>.json` |
| Thân, mặt, bàn tay gốc | `forge/cache_*.pkl`, `forge/face/base.pkl`, `forge/tex_*` | có sẵn, không sửa | |
| Tranh thẻ và mảnh ghép | chụp mô hình ngay trong game (Three.js) bằng Chrome ẩn, nhiều lớp sáng, rồi ghép nền | `cards/cap.mjs`, `cards/splash.py` | `game3/art/<id>-s.webp`, `-b.webp`, `-p.webp` |
| Nền thẻ riêng | vẽ bằng mã | `cards/bgx.py` | `cards/raw/BG<id>_0.bin` |
| Biểu tượng chiêu | vẽ bằng mã, dán thêm dáng thật của tướng | `ui/ic17.py` trở đi | `game3/art/sk-<id>.webp` |
| Chiêu, hiệu ứng | JavaScript, Three.js | `game3/src/59*_new.js` | |

Thứ tự bắt buộc: mô hình → đăng ký vào game → chiêu → nền → thẻ → biểu tượng → kiểm → lên web.

## 1. Chốt ý tưởng
Tự chốt, ít hỏi. Cần: `id` chữ thường không dấu, chưa dùng trong `game3/src/06_lq.js`; tên tiếng Anh hai từ; danh hiệu; bậc; hai màu; kiểu tóc; dáng người; vũ khí; **một** món làm nên bóng dáng riêng (vầng sau lưng, cánh, đồ bay quanh); tính cách; 4 chiêu và tuyệt kỹ.
- Bậc: `C R SR SSR UR EX SX GX` (thấp tới cao).
- Xem lại 6 tướng gần nhất để không trùng tóc, màu, vũ khí, dáng.
- Chủ dự án chê: khối thô, trẻ con, mặt như người thật, nam ẻo lả hay đứng dạng chân, tướng nào cũng tóc dài, giống nhân vật game khác, hồi máu.

## 2. Mô hình
Chép `forge/heroes/q18_mau.py` thành `q19.py` (số chưa dùng), đổi `id`, tên hàm, và hai chỗ `q18_mau` ở dòng cuối. Tệp mẫu có chú thích từng phần. Mẫu đẹp để học: nam `q16.py` (4 tướng mới nhất), nữ và nam `q13.py`, `q12.py`.

Trục: `+y` lên, `+z` trước mặt, `+x` tay trái tướng. Mét. Vũ khí có gốc ở chỗ nắm, lưỡi theo `+y`.

**Hàm hay dùng** (`c` là tướng đang dựng):
| Hàm | Dựng gì | Tham số chính |
|---|---|---|
| `suit(c,áo_lót,áo_khoác,y1=,vest=,fl=,cuff=)` | bộ áo khoác dài | `y1` vạt thấp tới đâu, `fl` độ xòe |
| `plate_(c,4)` | giáp ngực kín | số múi bụng |
| `dress(c,vải,giữa,top=,armor=)` | thân váy nữ | `top` độ hở cổ, giữ kín đáo |
| `sk2(c,vải,vải_trong,y1=,ys=,fl=)` | váy, tà hai lớp | |
| `blt(c,'leather',h=)` `tas(c,((góc,dài),..))` | thắt lưng, giáp hông | |
| `pads(c,cỡ,lớp,'metal',(góc gai),chất_gai,L=)` | giáp vai | để `()` nếu không muốn gai |
| `limbs(c,'metal','leather',claw=,heel=,thigh=)` | tay, chân, giày | `claw=0` ngón tròn |
| `slv(c,vải,lót)` `cp(c,vải,lót,y1=,a0=,flare=)` `col(c,vải,lót,cao,góc,xòe)` | tay áo rộng, áo choàng, cổ áo | |
| `hM(c,(gốc,thân,ngọn),L=,up=,back=,sp=,grav=,wave=,bang=)` | tóc nam | `L` .08 sát đầu, .15 ngắn, .30 vừa, 1.2 dài |
| `hF(c,(..),L=,wave=,side=,bang='curtain'/'fringe'/'blunt')` | tóc nữ | |
| `tiara(c,h,..)` `halo(c,..)` | vương miện, vầng sau lưng | |
| `tube`, `sp`, `blade_`, `ring3`, `ball`, `gem`, `flower` | khối cơ bản cho vũ khí, trang sức | luôn có `w='@tên_nút'` |
| `wpn(c,'R'/'L',W='weapon'/'weapon2')` | gắn vũ khí vào tay | |
| `orbs(c,n,hàm(W,i),r=,y=)` | đồ bay quanh, nút `orb0..` | chiêu lấy lại bằng `P12` |

Nút xoay được: `c.ND['halo']=dict(parent='chest',pivot=[x,y,z],anim='spin',sp=.04)`.

**`Z(...)`** ở cuối mỗi tướng: đèn, màu, mặt, mắt, da, chất liệu, vải hoa văn, chiều cao, tỉ lệ. Chất liệu có sẵn: `main metal gold suit cloth lining gem glow boot glove leather steel white`; thêm bằng `SM(màu,nhám,sheen=)` (vải), `MT(màu,nhám)` (kim loại), `dict(c=,emit=,ec=)` (phát sáng). Hoa văn vải: `dia sun wave star rose cross check stripe feath inlay`. Tỉ lệ nam vững: `hh` 1.88 đến 2.02, `uni` 1.10 đến 1.16, `shoulder` 1.22 đến 1.28.
Mặt: chỉ chỉnh `eyeh browang browth tilt low smile` và màu, giữ kiểu anime. Không đụng `forge/face`, `forge/lib/hface.py`, vì sẽ đổi mặt mọi tướng cũ.

```
python pt.py hero-gen q19
python pt.py hero-view <id> bust,wide,back 10 420
```
**Mở `tmp/<id>.png` ra nhìn.** Soi: mặt có đẹp không, tóc có thành cục hay xuyên trán, giáp xuyên áo, vũ khí nằm đúng tay, bóng dáng nhìn xa có nhận ra không. Sửa và xem lại, thường 3 đến 6 vòng. Chưa đẹp thì chưa đi tiếp. Rồi:
```
python pt.py hero-export <id>
```
Nên khoảng 150 đến 300 nghìn tam giác, tệp 1,5 đến 4 MB.

## 3. Đăng ký và viết chiêu
1. `game3/src/59m_new.js`: thêm `id` vào chuỗi `ON12`.
2. `game3/src/33b_d12.js`: thêm một mục vào `D12`:
   `id:['khung',độ_dữ 0-.5,lơ_lửng 0-.24,'nền',[chiêu1,chiêu2,chiêu3,tuyệt_kỹ,[đòn thường]],'âm tuyệt kỹ',[ngực x,y,z],[đầu x,y,z]]`
   - khung: `arden astoria celestine cyrus drake dunmore helianthe jaxon julian maren mortimer octavia sabine seiran theron tobias`
   - nền: `sword heavy castm staff`
   - động tác: `cutR cutL spinR spinL rushR riseR fallR jabR jabL thrR thrL palmR palmL callR callL gndR gndL bashL clawL roar dash`; tuyệt kỹ: `ucutR ucmbR ugndR uthrR upushL upushR uclawR`
   - âm: `bell blink card charm fireb ghoul grow holy howl iceb roar roars rock star taikor tick ult wind`
3. Tạo `game3/src/59r_new.js` (chữ kế tiếp), thêm tên tệp vào danh sách trong `game3/build.sh`, ngay sau tệp 59 cuối cùng. Bọc toàn bộ mã trong `{ }` để tên không đụng nhau.
4. Khai báo:
```js
{const C=['#màu1','#ffffff','#màu2'];
N12('id','Tên Tướng','The Title','UR',C[0],C[2],[7,2,F.star],1960,9.4,'Vai trò','Một câu kể chuyện.',[4,28],{
 b:B12('Đòn Thường',{vis:(f,s)=>P12(f,'orb0',s*2.4,C[0],.2),cs:C,f:F.spark,dmg:41,snd:'bolt'}),
 q:{n:'Tên',d:'Mô tả tiếng Việt, đúng số liệu.',cd:8,an:'castR',ai:['atk',3,30],f(f){ /* ... */ }},
 e:{n:'Tên',d:'...',cd:8,an:'castB',ai:['mob',0,70],f(f){ step12(f,{L:14,cs:C,f:F.spark,sh:140}) }},
 r:{n:'Tên',d:'...',cd:11,an:'castB',ai:['atk',2,34],f(f){ /* ... */ }},
 u:{n:'Tên',d:'...',ai:['atk',0,60],f(f){ ult12(f,{n:12,mk:i=>P12(f,'orb'+i%3,6,C[0]),cs:C,T:2.2,R:7,dot:18,fin:c=>fin12(f,c,{cs:C,dmg:280,r:6.5,f:F.star})}) }}
})}
```
   Sau bậc là: màu chính, màu phụ, dấu ấn, máu, tốc độ, vai trò, lời kể, tầm đánh của bot, bộ chiêu. Bậc EX trở lên có thêm 1 đến 2 chiêu: `xs:['x1'], x1:{..., ic:['id','q']}`.
- Khuôn có sẵn trong `59m_new.js`: `B12 sGo march rang rush12 step12 cage12 flurry ult12 fin12 drop12 orbN fallN`. Lõi: `shoot aoe hurt stat slash boom ring decal em zone ent after` trong `21_fx.js`, `50_combat.js`.
- `P12(f,'nút',cỡ,màu,sáng)` lấy đúng vật thể từ mô hình tướng làm đạn hay vật rơi. Luôn ưu tiên cách này hơn khối cầu, khối hộp.
- Trạng thái: `slow root stun freeze burn blind confuse charm seal shield haste armor invis`. Không hồi máu.
- Mẫu chiêu lớn: phân thân, vết nứt, cổng, tượng khổng lồ trong `59q_new.js`.
- Đặt tên mới thì tìm trong `game3/src` xem đã có chưa. Trùng tên từng làm game đứng.
- Vật tự thêm vào cảnh phải tự dọn: dùng `ent({... end:kill,kill})` hoặc `FX.add`.
```
python pt.py build
python pt.py check
python pt.py skills <id> 1,2.2,3.7
```
Mở `tmp/skills-<id>.jpg`: hiệu ứng có hiện không, có che kín màn hình không, có lỗi in ra không. Lỗi 404 của ảnh thẻ lúc này là bình thường.

## 4. Nền thẻ riêng
Thêm vào `cards/bgx.py` một hàm **trùng tên id**, trước dòng `for f in sys.argv`. Khung 840×1120. Có: `I(trên,dưới)` nền chuyển màu, `.glow .add .over .neon .stars`, `mk(hàm vẽ cairo)`, `poly`, `gb` làm mờ, `noise(seed)`, `spr('id',x,y,cao)` bóng tướng thật, kết bằng `b.save('id')`. Xem `orion()` (cổng lồng nhau) và `bodhi()` (hoa sen, cột vàng). Nền phải kể đúng câu chuyện của tướng, tối hơn nhân vật, chỗ sáng nhất nằm sau đầu.
```
python pt.py bg <id>
```

## 5. Thẻ
Thêm vào cuối `cards/cfg.mjs`:
```js
CFG.id={no:1,pk:'s',ry:0,p:{},mo:['block',.15,0],ac:[.25,-.06,2.1,.06],face:{angry:0},big:3,cam:{pos:[.10,1.10,3.0],at:[.04,1.62,0],fov:42,roll:-.03},wind:[-.22,.08,-.14,1.0,.1],bg:['id',0],g:{bgx:.24,k:1.0,u:.4,r1:1.8,r2:1.7,c1:'#sáng1',c2:'#sáng2',glow:.4,gc:'#viền'}};
```
- `mo`: [dáng, thời điểm 0-1, lật gương 0/1]. Dáng: `block cheer hook hookx hvy idF idL idN idP idS k2sl k2spin k2stab kdual kraise kthrow pist0 rA rAx rBx scr shd swA thr`. Kiếm to `rAx`, song kiếm `kdual`, dao ngắn `block` (kiếm dài mà dùng `block` là lưỡi che mất mặt), pháp sư `idS` `scr`, bay nhảy `k2spin` `hookx`.
- `ac`: [góc quay, độ cao máy, khoảng cách, nghiêng].
- `no:1` ẩn đồ bay quanh để không che mặt.
Thêm vào `cards/the.json`:
```json
{"id":{"S":[0.10,0.34,0.5],"mood":{"bgx":0.40,"bgs":1.05,"bgt":null,"bgk":0,"bgb":2.2,"glow":0.12,"ray":0.05,"fog":0.05,"vig":0.8,"emb":26,"sat":1.06,"con":1.12,"paint":0.6}}}
```
`S` = [cỡ đầu, đầu ở cao bao nhiêu, ngang bao nhiêu]. Cỡ đầu .085 đến .105 là tướng to, đúng gu. `bgx` là độ sáng nền.
```
python pt.py card <id> 480     (nháp)
python pt.py card <id>         (bản thật)
```
Mở `tmp/card-<id>.jpg`: tướng phải to, thấy rõ mặt và vũ khí, không cụt tay, dáng hợp tính cách, nền riêng nhìn ra được. Không ưng thì đổi `mo`, `ac`, `S` rồi chụp lại.

## 6. Biểu tượng chiêu
Tạo `ui/ic18.py` (số kế tiếp, tự được nạp), mở đầu `from ic17 import *`. Mỗi chiêu một hàm: `id_b id_q id_e id_r id_u`.
```python
C1='#màu1'
ic('id_b',C1,'#màu2')(lambda s:swp(s,dg_(C1),C1,.74))
@ic('id_q',C1,'#màu2')
def _(s):s.bg((0,0),rays=1.4);fig_(s,0,.05,.8,C1);s.sparks(30,0,0,1.,C1,1.6)
ic('id_e',C1,'#màu2')(lambda s:dshI(s,lambda s,x,y,r,sc:fig_(s,x,y,sc,C1),C1,.86,rot=0))
ic('id_r',C1,'#màu2')(lambda s:rise(s,dg_(C1),C1,.8))
@ic('id_u',C1,'#màu2')
def _(s):s.bg((0,0),rays=2.2);magic(s,0,.1,.95,6,4,C1,.6);fig_(s,0,.05,.85,C1);s.sparks(40,0,0,1.05,C1,1.8)
thatmau('id')
```
Phải đủ cả năm `b q e r u`, thiếu một cái là lệnh báo lỗi.
`fig_` dán dáng thật của tướng, `plm_` bàn tay, `rif_` vết nứt, `gat_` cổng, `dg_` `gs_` kiếm. Khung có sẵn: `swp proj dshI rise fall`. Không vẽ người bằng hình tròn, tam giác vì nhìn như quân cờ.
```
python pt.py icons <id>
```

## 7. Kiểm rồi đưa lên
```
python pt.py build
python pt.py check
python pt.py serve 4188      vào Tướng, Chi tiết, Luyện tập với tướng mới
python pt.py push "Tướng mới: Tên"
python pt.py deploy
git add -A && git commit -m "Tướng mới: Tên" && git push origin source
```
Danh sách cần đủ: `forge/hero/<id>.json`, ba ảnh `<id>-s -b -p`, `sk-<id>.webp`, có trong `ON12`, `D12`, `build.sh`, `cfg.mjs`, `the.json`.

Tướng chỉ lấy bằng cách đổi: thêm vào `GXR` (tướng cần có) và `GXD` (bụi ấn) trong `80_ui.js`, hoặc để admin đặt trong tab Đổi tướng.

## Khi máy trục trặc
- `bpy` không cài được: phải là Python 3.13 bản 64 bit. Nhiều bản Python thì gọi `py -3.13 pt.py ...`.
- Chụp thẻ ra ảnh đen hay treo: đặt `$env:PT_SOFT=1` rồi chạy lại (chậm hơn, chạy bằng CPU).
- Không thấy Chrome: đặt `$env:PT_CHROME` tới tệp chrome.exe hoặc msedge.exe.

## Ghi thêm (đợt 16, 17)
- `forge/nodespr.py <id> <nút> <tên> [xoay z] [xoay y] [mẫu]`: chụp riêng vũ khí hay đồ bay quanh của tướng ra `cards/spr/<tên>.png`; trong `ui/icNN.py` dán bằng `nod_('<tên>',x,y,cao,xoay,...)`. Xem mẫu ở `ui/ic19.py`.
- Hậu kỳ do tuyệt kỹ điều khiển: `PXF.sv=[x,y,hút,xoắn]`, `PXF.rb` (đơn sắc đỏ đen), `PXF.gp=[khe,góc,x,y]` (xé màn hình). Đặt lại mỗi khung, ngừng đặt thì tự tắt.
- Góc máy riêng: gán `G.cam=(p,b,dt)=>{...;return 1}`; `G.roll` lật nghiêng góc nhìn thứ nhất.
- Bộ chiêu mới viết tiếp vào `game3/src/59r_new.js` (dùng chung khối với `59q_new.js`). Cung điện và boss ở `73c_palace.js`; luật lượt đấu và quà ở `lib/boss.js` của nhánh main.

## Tuyệt dáng (TUYỆT DÁNG) cho EX/SX/GX
`game3/src/79e_signature.js`: bảng `SIGX` theo id: `p` dáng lấy đà, `f` dáng chốt, `mv` (lift/step), `x(u)` hiệu ứng. Thử bằng `node t/sg.mjs id1,id2 1.6,2.6`.

## Tóc và thẻ (chuẩn mới, 27/12)
- Tóc: dùng `cut(...)` trong `forge/heroes/cut.py`, đừng dùng `hM/hF` cho tóc mới vì chân tóc bị cục như tóc xoắn. Mẫu: Valen, Kestra (`q19.py`), Evander (`q16.py`), Leoric (`q15.py`), Evangeline (`q11.py`).
- Thẻ bậc Tối thượng: trong `cards/cfg.mjs` dùng `sx:1, ik:{hips,chest,hR,hL,dR,dL,head,hs…}` để đặt dáng riêng; cỡ đầu `S` khoảng .095 đến .103; nền riêng ở `cards/bgx.py`.

## Tóc (28/12)
`flows` trong `forge/heroes/common.py` giờ tự dựng tóc cắt lớp cho cả `hM/hF`, phủ kín thái dương. Tướng vuốt ngược ghi ở `SLICK`, đội mũ ở `HATS`, tóc hất mạnh ở `LIFTY`. Cổ áo cao thì tóc tự giấu vào trong (`tuck`). Mép lọn tóc tưa sợi nằm ở nhánh `HV2` của `30_hero.js`.
