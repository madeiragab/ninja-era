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
def fases(partes,total,titulo,aria,cap=''):
    """barra única dividida em fases: partes=[(nome,pv)]"""
    x=30;W=540;b=t(300,22,titulo,14,INK,'middle',700);cores=[AZ,'#4a7aa6',VM,'#7a2e2a']
    for i,(n,pv) in enumerate(partes):
        w=int(W*pv/total)
        b+=f'<rect x="{x}" y="40" width="{w-3}" height="46" rx="4" fill="{cores[i%4]}" opacity="0.88"/>'+t(x+(w-3)//2,68,str(pv),19,'#f6efdc','middle',700)+t(x+(w-3)//2,108,n,12.5)
        x+=w
    b+=t(300,134,f'vida total do encontro: {total}',13,TX,'middle',400,True)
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
