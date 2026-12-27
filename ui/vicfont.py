# chữ Thắng / Thua: serif nét đều, đổi thành đường vẽ
import glob,json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
D='/tmp/t/node_modules/@fontsource/philosopher/files/philosopher-%s-700-normal.woff2'
F=[TTFont(D%s) for s in('latin','latin-ext','vietnamese') if glob.glob(D%s)];C=[f.getBestCmap() for f in F]
def line(t,tr=0):
    x=0;P=[];U=F[0]["head"].unitsPerEm
    for ch in t:
        if ch==' ':x+=F[0]['hmtx'][C[0][32]][0]*1.15;continue
        f,c=next((f,c) for f,c in zip(F,C) if ord(ch) in c);g=c[ord(ch)];p=SVGPathPen(f.getGlyphSet(),ntos=lambda v:str(int(round(v))));f.getGlyphSet()[g].draw(TransformPen(p,(1000/U,0,0,-1000/U,x*1000/U,0)));P.append(p.getCommands());x+=f['hmtx'][g][0]+tr
    return [round(x*1000/U),''.join(P)]
o={'w':line('Chiến thắng',6),'l':line('Thất bại',6)}
open('/home/claude/game3/src/71c_vic.js','w').write('/* ============================================================ CHỮ KẾT QUẢ: serif nét đều, sinh từ ui/vicfont.py */\nconst VTX='+json.dumps(o,separators=(',',':'))+";\nconst vicT=win=>{const[w,d]=VTX[win?'w':'l'];return `<svg viewBox=\"-20 -1130 ${w+40} 1460\" role=\"img\" aria-label=\"${win?'Chiến thắng':'Thất bại'}\"><defs><linearGradient id=\"vG\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\".2\" stop-color=\"${win?'#fffdf6':'#eef1f7'}\"/><stop offset=\"1\" stop-color=\"${win?'#f0dfb6':'#c3cad8'}\"/></linearGradient></defs><path d=\"${d}\" style=\"fill:url(#vG);stroke:none\"/></svg>`};\n");print({k:(v[0],len(v[1])) for k,v in o.items()},F[0]['head'].unitsPerEm)
