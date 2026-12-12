# Diagramas em SVG no estilo do Manual (tinta, azul e vermelho). Só ilustram números que já estão nas tabelas.
INK,AZ,VM,TX='#1b1714','#2d6390','#a8231c','#4a4038'
def _fig(vb_h,aria,corpo,cap=''):
    c=f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'  <figure class="diag"><svg viewBox="0 0 600 {vb_h}" role="img" aria-label="{aria}"><g font-family="Georgia,serif">{corpo}</g></svg>{c}</figure>'
def t(x,y,s,sz=13,fill=TX,anc='middle',w=None,it=False):
    return f'<text x="{x}" y="{y}" text-anchor="{anc}" font-size="{sz}" fill="{fill}"'+(f' font-weight="{w}"' if w else '')+(' font-style="italic"' if it else '')+f'>{s}</text>'
def barras_h(itens,aria,cap='',cor=AZ,esc=None,rot_dir=None):
    """itens: [(rótulo,valor,rótulo_valor)] barras horizontais"""
    m=esc or max(v for _,v,_ in itens)
    h=40+len(itens)*34;b=''
    for i,(r,v,lv) in enumerate(itens):
        y=24+i*34;w=max(6,int(380*v/m))
        b+=t(150,y+16,r,13.5,INK,'end')+f'<rect x="162" y="{y}" width="{w}" height="22" rx="3" fill="{cor}" opacity="{0.45+0.5*v/m:.2f}"/>'+t(162+w+8,y+16,lv,13,INK,'start',700)
    return _fig(h,aria,b+f'<path d="M162 14V{h-8}" stroke="{INK}" stroke-width="1.5"/>',cap)
def fases(partes,total,titulo,aria,cap='',rot='vida total do encontro'):
    """barra única dividida em fases: partes=[(nome,pv)]"""
    x=30;W=540;b=t(300,22,titulo,14,INK,'middle',700);cores=[AZ,'#4a7aa6',VM,'#7a2e2a']
    for i,(n,pv) in enumerate(partes):
        w=int(W*pv/total)
        b+=f'<rect x="{x}" y="40" width="{w-3}" height="46" rx="4" fill="{cores[i%4]}" opacity="0.88"/>'+t(x+(w-3)//2,68,str(pv),19,'#f6efdc','middle',700)+t(x+(w-3)//2,108,n,12.5)
        x+=w
    b+=t(300,134,f'{rot}: {total}',13,TX,'middle',400,True)
    return _fig(150,aria,b,cap)
def progresso_risco(aria,cap=''):
    b=t(300,22,'Progresso contra risco',14,INK,'middle',700)
    b+=t(30,58,'progresso',13,AZ,'start',700)+t(30,106,'risco',13,VM,'start',700)
    for i in range(5):
        b+=f'<rect x="{110+i*84}" y="40" width="74" height="26" rx="3" fill="{AZ if i<3 else "none"}" stroke="{AZ}" stroke-width="1.5" opacity="{0.9 if i<3 else 0.7}"/>'
    for i in range(4):
        b+=f'<rect x="{110+i*105}" y="88" width="95" height="26" rx="3" fill="{VM if i<1 else "none"}" stroke="{VM}" stroke-width="1.5" opacity="{0.9 if i<1 else 0.7}"/>'
    b+=t(300,140,'o desafio termina quando o objetivo é alcançado ou o risco chega ao limite',13,TX,'middle',400,True)
    b+=t(110+5*84-10,58,'objetivo',12,INK,'end')+t(110+4*105+10,106,'limite',12,INK,'end') if False else ''
    return _fig(160,aria,b,cap)

# ---- ícones de tinta (60x60) e vinhetas ----
def _ic(d,extra=''):
    return f'<g fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{d}</g>{extra}'
ICONES={
'kunai':_ic('<path d="M30 6 38 24 30 44 22 24Z" fill="#1b1714"/><path d="M30 44V52"/><circle cx="30" cy="55" r="3"/>'),
'shuriken':_ic('<path d="M30 4 36 24 56 30 36 36 30 56 24 36 4 30 24 24Z" fill="#1b1714"/>',f'<circle cx="30" cy="30" r="4" fill="#ece6d8"/>'),
'pergaminho':_ic('<rect x="12" y="12" width="36" height="36" rx="2" fill="#ece6d8"/><path d="M12 12c-6 0-6 8 0 8M48 40c6 0 6 8 0 8M20 24h20M20 32h20M20 40h12"/>',f'<circle cx="30" cy="30" r="0"/>'),
'katana':_ic('<path d="M8 52 50 10"/><path d="M44 8 52 16"/><path d="M12 48 8 52" stroke-width="5"/>',f'<path d="M40 14l6 6" stroke="{VM}" stroke-width="3"/>'),
'colete':_ic('<path d="M16 8 24 12h12l8-4 10 12-8 6v26H14V26L6 20Z" fill="#ece6d8"/><path d="M30 12v42M22 30h-2M40 30h-2"/>'),
'marionete':_ic('<circle cx="30" cy="22" r="6"/><path d="M30 28v14M30 34l-9 6M30 34l9 6M30 42l-6 12M30 42l6 12M30 4v12M16 4l10 18M44 4 34 22"/>'),
'balanca':_ic('<path d="M30 8v44M16 52h28M10 18h40"/><path d="M10 18 4 34h12ZM50 18 44 34h12Z"/>'),
'torre':_ic('<path d="M22 54V26l8-10 8 10v28ZM14 26h32M18 20h24M26 54v-10h8v10"/>'),
'ponte':_ic('<path d="M4 38h52M4 44h52M10 38v14M50 38v14M16 38v6M24 38v6M32 38v6M40 38v6M4 24c10 14 42 14 52 0" />'),
'ampulheta':_ic('<path d="M16 8h28M16 52h28M18 8c0 14 24 14 24 22S18 38 18 52M42 8c0 14-24 14-24 22s24 8 24 22"/>',f'<path d="M24 46h12" stroke="{VM}" stroke-width="3"/>'),
'etiqueta':_ic('<rect x="14" y="6" width="32" height="48" rx="2" fill="#ece6d8"/><path d="M22 18h16M22 26h16M30 32v14"/>',f'<path d="M20 12h20" stroke="{VM}" stroke-width="3"/>'),
'dado':_ic('<path d="M30 4 54 20v22L30 56 6 42V20Z" fill="#ece6d8"/><path d="M6 20 30 34 54 20M30 34v22"/>'),
'fogueira':_ic('<path d="M30 8c8 10 14 16 8 28-3 6-13 6-16 0-5-10 4-14 8-28Z"/><path d="M10 54l40-8M10 46l40 8"/>',f'<path d="M30 28c4 5 4 9 0 11-4-2-4-6 0-11Z" fill="{VM}" stroke="none"/>'),
'mascara':_ic('<path d="M10 12h40v18c0 14-8 22-20 24C18 52 10 44 10 30Z" fill="#ece6d8"/><path d="M20 26h8M32 26h8M26 40h8"/>'),
'ferradura':_ic('<path d="M16 8v34c0 10 28 10 28 0V8"/><path d="M16 20h-4M44 20h4M16 32h-4M44 32h4"/>'),
}
def vinheta(nomes,cap=''):
    n=len(nomes);gap=600/(n+1);b=''
    for i,nm in enumerate(nomes):
        b+=f'<g transform="translate({int(gap*(i+1)-30)},10) scale(0.95)">{ICONES[nm]}</g>'
    b+=f'<path d="M40 82c120-7 200 5 520-2" stroke="{INK}" stroke-width="2.5" fill="none" stroke-linecap="round" opacity="0.8"/>'
    return _fig(92,'Vinheta decorativa em tinta: '+', '.join(nomes),b,cap)
def barras_duplas(itens,aria,leg,cap='',esc=None):
    """itens: [(rótulo,a,b)] duas barras por linha; leg=(nomeA,nomeB)"""
    m=esc or max(max(a,b) for _,a,b in itens);h=56+len(itens)*40;b=''
    b+=f'<rect x="162" y="8" width="14" height="12" fill="{AZ}" opacity="0.5"/>'+t(182,19,leg[0],12.5,INK,'start')+f'<rect x="300" y="8" width="14" height="12" fill="{VM}" opacity="0.8"/>'+t(320,19,leg[1],12.5,INK,'start')
    for i,(r,x,y) in enumerate(itens):
        yy=34+i*40;w1=max(4,int(360*x/m));w2=max(4,int(360*y/m))
        b+=t(150,yy+22,r,13.5,INK,'end')+f'<rect x="162" y="{yy}" width="{w1}" height="14" rx="2" fill="{AZ}" opacity="0.5"/>'+t(162+w1+6,yy+12,str(x),12.5,INK,'start')+f'<rect x="162" y="{yy+17}" width="{w2}" height="14" rx="2" fill="{VM}" opacity="0.8"/>'+t(162+w2+6,yy+29,str(y),12.5,INK,'start',700)
    return _fig(h,aria,b+f'<path d="M162 28V{h-8}" stroke="{INK}" stroke-width="1.5"/>',cap)
def grau_escada(aria,cap=''):
    ms=[('−4','× 0,0625',0.0625),('−3','× 0,125',0.125),('−2','× 0,25',0.25),('−1','× 0,5',0.5),('igual','× 1',1),('+1','× 2',2),('+2','× 4',4),('+3','× 8',8),('+4','× 16',16)]
    import math
    b=t(300,18,'Diferença de Grau em relação ao grupo',14,INK,'middle',700);base=170
    for i,(g,l,v) in enumerate(ms):
        h=int(14+(math.log2(v)+4)*12);x=34+i*60
        b+=f'<rect x="{x}" y="{base-h}" width="44" height="{h}" rx="3" fill="{VM if v>1 else (INK if v==1 else AZ)}" opacity="{0.9 if v>=1 else 0.6}"/>'+t(x+22,base-h-6,l,11.5,INK,'middle',700)+t(x+22,base+16,g,12.5)
    b+=f'<path d="M24 {base}H580" stroke="{INK}" stroke-width="1.5"/>'
    return _fig(198,aria,b,cap)

def ciclo(aria,cap=''):
    passos=[('1','Situação','mestre'),('2','Declaração','jogador'),('3','Resolução','mestre'),('4','Consequência','mestre')]
    b=''
    for i,(n,nome,q) in enumerate(passos):
        x=30+i*140
        b+=f'<rect x="{x}" y="40" width="120" height="70" rx="6" fill="{AZ if q=="jogador" else "#ece6d8"}" fill-opacity="{0.22 if q=="jogador" else 1}" stroke="{INK}" stroke-width="2"/>'+t(x+60,66,n,20,VM,'middle',700)+t(x+60,88,nome,14,INK,'middle',700)+t(x+60,103,q,11.5,TX,'middle',400,True)
        if i<3: b+=f'<path d="M{x+122} 75H{x+138}" stroke="{INK}" stroke-width="2.5" marker-end="url(#ar)"/>'
    b+=f'<defs><marker id="ar" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>'
    b+=f'<path d="M530 116c0 28-80 34-230 34S70 144 90 116" fill="none" stroke="{VM}" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#ar)"/>'+t(300,146,'o ciclo recomeça',12.5,VM,'middle',400,True)
    return _fig(160,aria,b,cap)
def relogio(n,cheias,aria,cap=''):
    import math
    cx,cy,r=300,70,52;b=''
    for i in range(n):
        a0=-math.pi/2+i*2*math.pi/n;a1=-math.pi/2+(i+1)*2*math.pi/n
        x0,y0=cx+r*math.cos(a0),cy+r*math.sin(a0);x1,y1=cx+r*math.cos(a1),cy+r*math.sin(a1)
        b+=f'<path d="M{cx} {cy}L{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}Z" fill="{VM if i<cheias else "#ece6d8"}" fill-opacity="{0.85 if i<cheias else 1}" stroke="{INK}" stroke-width="2.2"/>'
    b+=t(cx,cy+r+22,f'{cheias}/{n}',15,INK,'middle',700)
    return _fig(150,aria,b,cap)

def _no(x,y,r,nome,dup=False):
    c=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ece6d8" stroke="{INK}" stroke-width="2.5"/>'
    if dup: c+=f'<circle cx="{x}" cy="{y}" r="{r-5}" fill="none" stroke="{VM}" stroke-width="2"/>'
    return c+t(x,y+r+16,nome,12.5,INK,'middle',700)
def _li(x1,y1,x2,y2,rot):
    mx,my=(x1+x2)/2,(y1+y2)/2
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{INK}" stroke-width="2" stroke-dasharray="7 5"/>'+t(mx,my-6,rot,11.5,VM,'middle',400,True)
def mapa_regional(aria,cap=''):
    b=f'<rect x="10" y="8" width="580" height="276" rx="8" fill="{AZ}" fill-opacity="0.12" stroke="{INK}" stroke-width="1.5"/>'
    b+=f'<path d="M20 30c60 20 40 70 100 90s30 30 30 30" fill="none" stroke="{AZ}" stroke-width="5" opacity="0.7"/>'+t(60,60,'rio Kuro',11.5,AZ,'middle',400,True)
    b+=_li(150,150,320,90,'1 dia')+_li(150,150,200,240,'algumas horas')+_li(150,150,470,200,'1 a 2 dias, de barco')+_li(320,90,440,45,'1 dia')
    b+=_no(150,150,18,'Vila das Marés',True)+_no(320,90,12,'Porto Mizuhara')+_no(470,200,12,'Ilha de Shioiwa (farol)')+_no(440,45,10,'Ilha do Norte')+_no(200,240,10,'Vila pesqueira')
    b+=t(300,276,'Escala regional: tempos narrativos entre as ligações',11.5,TX,'middle',400,True)
    return _fig(296,aria,b,cap)
def mapa_vila(aria,cap=''):
    def bl(x,y,w,h,n,cor='#ece6d8'): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{cor}" stroke="{INK}" stroke-width="2"/>'+t(x+w/2,y+h/2+4,n,12.5,INK,'middle',700)
    b=f'<path d="M20 110H580M300 20V190" stroke="{INK}" stroke-width="10" opacity="0.18"/>'
    b+=bl(220,16,160,60,'Sede do Kage e conselho')+bl(410,16,170,60,'Academia e hospital')
    b+=''.join(bl(20+i*75,16,68,40,n,'#d9c49a') for i,n in enumerate(['Mizuhara','Hoshinami','Kurogane']))
    b+=''.join(bl(20+i*75,64,68,40,n,'#d9c49a') for i,n in enumerate(['Amakiri','Shiranome']))
    b+=bl(20,130,250,60,'Comércio')+bl(330,130,250,60,'Porto e mercado',f'{AZ}33')
    b+=t(300,212,'Escala da vila: cada distrito é uma região narrativa',11.5,TX,'middle',400,True)
    return _fig(224,aria,b,cap)
