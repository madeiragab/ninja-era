# Ícones e cartão do jutsu para o Livro II
S='fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"'
F='fill="currentColor"'
SIM={
'acao':f'<path {F} d="M8 1.8l6.2 6.2L8 14.2 1.8 8z"/>',
'bonus':f'<path {F} d="M9.4 1L3 9.2h4.2L6.4 15l6.6-8.4H8.8z"/>',
'reacao':f'<g {S}><path d="M3.5 5.5h6.8a3.2 3.2 0 0 1 0 6.4H6"/><path d="M6 3L3.5 5.5 6 8"/></g>',
'chakra':f'<path {F} d="M8 1.2C8 1.2 3 6.8 3 10a5 5 0 0 0 10 0C13 6.8 8 1.2 8 1.2z"/><path fill="#fff" opacity=".45" d="M6 10.2a2 2 0 0 0 2 2" stroke="#fff" stroke-width="1.1" stroke-linecap="round"/>',
'r1':f'<rect {F} x="1.5" y="9" width="3.4" height="5" rx=".8"/><rect x="6.3" y="6" width="3.4" height="8" rx=".8" fill="currentColor" opacity=".22"/><rect x="11.1" y="2.5" width="3.4" height="11.5" rx=".8" fill="currentColor" opacity=".22"/>',
'r2':f'<rect {F} x="1.5" y="9" width="3.4" height="5" rx=".8"/><rect {F} x="6.3" y="6" width="3.4" height="8" rx=".8"/><rect x="11.1" y="2.5" width="3.4" height="11.5" rx=".8" fill="currentColor" opacity=".22"/>',
'r3':f'<rect {F} x="1.5" y="9" width="3.4" height="5" rx=".8"/><rect {F} x="6.3" y="6" width="3.4" height="8" rx=".8"/><rect {F} x="11.1" y="2.5" width="3.4" height="11.5" rx=".8"/>',
'pessoal':f'<circle {F} cx="8" cy="4.6" r="2.7"/><path {F} d="M2.6 14.6c0-3.2 2.4-5.4 5.4-5.4s5.4 2.2 5.4 5.4z"/>',
'area':f'<g {S}><circle cx="8" cy="8" r="6.2" stroke-dasharray="2.2 1.8"/></g><circle {F} cx="8" cy="8" r="2.6"/>',
'reflexos':f'<g {S}><path d="M2 13.5C6 13.5 11 10 13.5 2.5"/><path d="M2 9.5c3 0 6-2 8-6"/><path d="M2 5.5c1.6 0 3.2-.8 4.4-2.6"/></g>',
'fortitude':f'<path {F} d="M8 1.2l5.8 2.1v4.3c0 3.6-2.5 6.2-5.8 7.2-3.3-1-5.8-3.6-5.8-7.2V3.3z"/>',
'vontade':f'<g {S}><path d="M8 8.2a1.3 1.3 0 1 1 1.3-1.3 2.6 2.6 0 0 1-2.6 2.6A3.9 3.9 0 0 1 2.8 5.6 5.2 5.2 0 0 1 8 .9"/><path d="M9.3 6.9a3.9 3.9 0 0 1 3.9 3.9A5.2 5.2 0 0 1 8 15.1"/></g>',
'percepcao':f'<path {S} d="M1.2 8S3.8 3.2 8 3.2 14.8 8 14.8 8 12.2 12.8 8 12.8 1.2 8 1.2 8z"/><circle {F} cx="8" cy="8" r="2.4"/>',
'dano':f'<rect {S} x="2" y="2" width="12" height="12" rx="2.6"/><g {F}><circle cx="5.3" cy="5.3" r="1.1"/><circle cx="8" cy="8" r="1.1"/><circle cx="10.7" cy="10.7" r="1.1"/></g>',
'coop':f'<g {F}><circle cx="5.2" cy="4.8" r="2.2"/><circle cx="11" cy="4.8" r="2.2"/><path d="M1 13.6c0-2.6 1.8-4.4 4.2-4.4s4.2 1.8 4.2 4.4z"/><path d="M10.2 9.3c2.6-.4 4.8 1.4 4.8 4.3h-4.1c0-1.6-.3-3-.7-4.3z"/></g>',
# categorias
'c-ataque':f'<g {S}><path d="M2.5 13.5l8-8"/><path d="M10.5 5.5l1-3 2 2-3 1"/><path d="M13.5 13.5l-8-8"/><path d="M5.5 5.5l-1-3-2 2 3 1"/></g>',
'c-prender':f'<g {S}><rect x="1.5" y="5.5" width="7" height="5" rx="2.5"/><rect x="7.5" y="5.5" width="7" height="5" rx="2.5"/></g>',
'c-defesa':f'<path {S} d="M8 1.5l5.5 2v4c0 3.4-2.4 5.8-5.5 6.8-3.1-1-5.5-3.4-5.5-6.8v-4z"/><path {S} d="M5.5 8l1.8 1.8L10.8 6"/>',
'c-ilusao':f'<g {S}><path d="M8 8.2a1.3 1.3 0 1 1 1.3-1.3 2.6 2.6 0 0 1-2.6 2.6A3.9 3.9 0 0 1 2.8 5.6 5.2 5.2 0 0 1 8 .9"/><path d="M9.3 6.9a3.9 3.9 0 0 1 3.9 3.9A5.2 5.2 0 0 1 8 15.1"/></g>',
'c-clone':f'<circle {F} cx="5.5" cy="5" r="2.3"/><path {F} d="M1.4 14c0-2.8 1.8-4.8 4.1-4.8s4.1 2 4.1 4.8z"/><circle cx="11" cy="5" r="2.3" {S}/><path {S} d="M8.6 9.6c.6-.3 1.5-.4 2.4-.4 2.3 0 4 2 4 4.8h-4"/>',
'c-movimento':f'<g {S}><path d="M6 3.5h7"/><path d="M2 8h11"/><path d="M5 12.5h8"/><path d="M11 5.5L13.5 8 11 10.5"/></g>',
'c-suporte':f'<g {S}><path d="M8 14V3"/><path d="M4 7l4-4 4 4"/><path d="M3 14h10"/></g>',
'c-cura':f'<path {F} d="M6.2 1.5h3.6v4.7h4.7v3.6H9.8v4.7H6.2V9.8H1.5V6.2h4.7z"/>',
'c-selamento':f'<rect {S} x="2" y="2" width="12" height="12" rx="1.5"/><g {S}><path d="M5 5h6M8 5v6M5 11h6"/></g>',
'c-invocacao':f'<g {S}><path d="M3 11.5a3 3 0 0 1 1.2-5.8 4 4 0 0 1 7.6 0 3 3 0 0 1 1.2 5.8z"/><path d="M5 14.5h6"/></g>',
'c-sensor':f'<circle {F} cx="8" cy="8" r="1.6"/><g {S}><path d="M4.8 4.8a4.5 4.5 0 0 0 0 6.4M11.2 4.8a4.5 4.5 0 0 1 0 6.4"/><path d="M2.6 2.6a7.6 7.6 0 0 0 0 10.8M13.4 2.6a7.6 7.6 0 0 1 0 10.8"/></g>',
'c-utilidade':f'<g {S}><path d="M10.5 2.2a3.4 3.4 0 0 0-4 4.4L2 11.1 4.9 14l4.5-4.5a3.4 3.4 0 0 0 4.4-4L11.6 7.7 8.3 4.4z"/></g>',
}
SPRITE='<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+''.join(f'<symbol id="i-{k}" viewBox="0 0 16 16">{v}</symbol>' for k,v in SIM.items())+'</svg>'
CATICO={'Ataque':'c-ataque','Prender':'c-prender','Defesa':'c-defesa','Ilusão':'c-ilusao','Clone':'c-clone','Movimento':'c-movimento','Suporte':'c-suporte','Cura':'c-cura','Selamento':'c-selamento','Invocação':'c-invocacao','Sensor':'c-sensor','Utilidade':'c-utilidade'}
def ic(k): return f'<svg class="ic"><use href="#i-{k}"/></svg>'
def chip(cls,icon,txt,title): return f'<span class="ch {cls}" title="{title}">{ic(icon)}{txt}</span>'
def alcance(a):
    a=a.lower(); area='área' in a
    if 'pessoal' in a: return 'pessoal','pessoal',area
    if 'longe' in a: return 'r3','longe',area
    if 'perto' in a: return 'r2','perto',area
    return 'r1','corpo a corpo',area
ELK={'Fogo':('火','#c0392b'),'Água':('水','#2d6390'),'Vento':('風','#3d8a6a'),'Raio':('雷','#b8860b'),'Terra':('土','#7a5230'),'Yin':('陰','#4a3a6a'),'Yang':('陽','#b5651d'),'Yin-Yang':('陰陽','#4a3a6a')}
CSS='''<style>
.ic{width:1.05em;height:1.05em;vertical-align:-.17em;flex:none}
.jutsus{list-style:none;padding:0;margin:.3em 0 .8em;columns:2;column-gap:5mm}
.jutsus li{break-inside:avoid;margin:0 0 2.6mm;padding:1.7mm 2.2mm 1.9mm 2.4mm;background:rgba(255,250,236,.55);border:1px solid #dccaa0;border-left:2.4mm solid var(--rk);border-radius:1.8mm;font-size:8.7pt;line-height:1.38;box-shadow:0 .3mm .8mm rgba(60,40,10,.08)}
.jutsus li::before{content:none}
.jt{display:flex;align-items:flex-start;gap:1.8mm}
.rk{flex:none;display:grid;place-items:center;width:6.2mm;height:6.2mm;border-radius:50%;background:var(--rk);color:#fff8e8;font:700 9pt/1 Georgia,serif;box-shadow:inset 0 0 0 .5mm rgba(255,255,255,.25)}
.jt b{display:block;font-size:9.6pt;line-height:1.2;color:#1b1714}
.jt em{display:block;font-style:italic;font-size:7.6pt;color:#7a6a58;line-height:1.25}
.jt em span{font-style:normal;margin-left:1mm}
.chs{display:flex;flex-wrap:wrap;gap:.9mm;margin:1.3mm 0 1.2mm}
.ch{display:inline-flex;align-items:center;gap:.7mm;padding:.35mm 1.5mm .35mm 1.1mm;border-radius:5mm;font:600 7.2pt/1.25 system-ui,sans-serif;background:#efe3c6;color:#3b2f25;white-space:nowrap}
.ch.uso{background:#1b1714;color:#efe2c4}.ch.bonus{background:#b8860b;color:#fff8e8}.ch.reacao{background:#2f6f6a;color:#f2fbf8}
.ch.chakra{background:#dbe7f3;color:#1f4f7a}
.ch.dano{background:#f5d9d3;color:#8b2a1e}
.ch.def{background:#e7e0f0;color:#4a3a6a}
.ch.ctl{background:none;padding:0;border-radius:50%;width:4.4mm;height:4.4mm;justify-content:center;font:700 7.4pt/1 serif;color:#fff}
.ch.ctl.arvore{background:#3d7a3a}.ch.ctl.agua{background:#2d6390}
.ch.elm{position:static;background:none;color:#fff;border-radius:50%;width:4.4mm;height:4.4mm;padding:0;justify-content:center;font:700 7.2pt/1 serif}
.jutsus p{margin:0;color:#2b231c}
h3 .ic{width:1.15em;height:1.15em;color:#a8231c;margin-right:1.2mm}
.legenda{display:grid;grid-template-columns:1fr 1fr;gap:1.6mm 5mm;margin:2mm 0 3mm;font-size:9pt}
.legenda div{display:flex;align-items:center;gap:2mm}
.ranks{display:flex;gap:2mm;margin:2mm 0 3mm;flex-wrap:wrap}
.ranks div{display:flex;align-items:center;gap:1.4mm;font-size:8.6pt}
</style>'''
RKC={'E':'#8a8174','D':'#5d7a4a','C':'#2d6390','B':'#6a3d8f','A':'#b5651d','S':'#a8231c'}
DEF={'Reflexos':'reflexos','Fortitude':'fortitude','Vontade':'vontade','Percepção':'percepcao'}
def cartao(r,e):
    usos={'Ação':('uso','acao','ação'),'Ação bônus':('bonus','bonus','bônus'),'Reação':('reacao','reacao','reação')}[r['uso']]
    c=[chip(usos[0],usos[1],usos[2],r['uso'])]
    c.append(chip('chakra','chakra',str(r['custo']),'chakra'))
    i,t,area=alcance(r['alcance'])
    c.append(chip('alc',i,t,'alcance'))
    if area: c.append(chip('alc','area','área','área: todos na faixa'))
    d=r.get('defesa','—')
    if d in DEF: c.append(chip('def',DEF[d],d,'contra '+d))
    if r['dano'] not in('—',''): c.append(chip('dano','dano',e(r['dano']),'dano'))
    if r['tipo']!='Ninjutsu' and r['elemento'] in ELK:
        k,col=ELK[r['elemento']]; c.append(f'<span class="ch elm" style="background:{col}" title="{r["elemento"]}">{k[0]}</span>')
    if r['controle']=='Árvore': c.append('<span class="ch ctl arvore" title="Controle: treino da árvore">木</span>')
    if r['controle']=='Água': c.append('<span class="ch ctl agua" title="Controle: treino da água">水</span>')
    if r.get('cooperacao',1)>1: c.append(chip('coop','coop',str(r['cooperacao']),'ninjas'))
    jp=''
    if r['romaji'] and r['romaji']!=r['nome_pt']: jp=e(r['romaji'])
    if r.get('kanji'): jp+=f'<span lang="ja">{e(r["kanji"])}</span>'
    return (f'<li style="--rk:{RKC[r["rank"]]}"><div class="jt"><span class="rk" title="rank {r["rank"]}">{r["rank"]}</span>'
            f'<div><b>{e(r["nome_pt"])}</b>'+(f'<em>{jp}</em>' if jp else '')+'</div></div>'
            f'<div class="chs">{"".join(c)}</div><p>{e(r["efeito"])}</p></li>')
LEGENDA=f'''  <h3>Os ícones</h3>
  <div class="ranks">'''+''.join(f'<div><span class="rk" style="--rk:{RKC[k]}">{k}</span></div>' for k in 'EDCBAS')+'''<div>do mais fraco ao mais forte</div></div>
  <div class="legenda">
    <div>'''+chip('uso','acao','ação','')+chip('bonus','bonus','bônus','')+chip('reacao','reacao','reação','')+'''Uso no turno</div>
    <div>'''+chip('chakra','chakra','4','')+'''Custo em chakra</div>
    <div>'''+chip('alc','r1','corpo a corpo','')+chip('alc','r2','perto','')+chip('alc','r3','longe','')+'''Alcance</div>
    <div>'''+chip('alc','pessoal','pessoal','')+chip('alc','area','área','')+'''Só em si / todos na faixa</div>
    <div>'''+chip('def','reflexos','Reflexos','')+chip('def','fortitude','Fortitude','')+'''Defesa do alvo</div>
    <div>'''+chip('def','vontade','Vontade','')+chip('def','percepcao','Percepção','')+'''Defesa do alvo</div>
    <div>'''+chip('dano','dano','2d6','')+'''Dano (+ bônus da disciplina)</div>
    <div><span class="ch ctl arvore">木</span><span class="ch ctl agua">水</span>Controle: treino da árvore / da água</div>
    <div>'''+chip('coop','coop','2','')+'''Ninjas necessários</div>
    <div><span class="ch elm" style="background:#c0392b">火</span>Elemento, fora do ninjutsu</div>
  </div>
'''

SIM2={
'alvo':f'<g {S}><circle cx="8" cy="8" r="5.6"/><path d="M8 .8v3.4M8 11.8v3.4M.8 8h3.4M11.8 8h3.4"/></g><circle {F} cx="8" cy="8" r="1.6"/>',
'duracao':f'<g {S}><path d="M4 1.8h8M4 14.2h8"/><path d="M4.8 1.8c0 3.4 3.2 4.2 3.2 6.2s-3.2 2.8-3.2 6.2M11.2 1.8c0 3.4-3.2 4.2-3.2 6.2s3.2 2.8 3.2 6.2"/></g><path {F} d="M6.2 13.4c.4-1.6 1.8-2.2 1.8-2.2s1.4.6 1.8 2.2z"/>',
}
SPRITE=SPRITE.replace('</svg>',''.join(f'<symbol id="i-{k}" viewBox="0 0 16 16">{v}</symbol>' for k,v in SIM2.items())+'</svg>')
CSS=CSS.replace('</style>','''.jt b{font-size:9.8pt}
.jt .tr{display:block;font-size:8.4pt;color:#8b2a1e;font-style:italic;line-height:1.25}
.jt .tr span{font-style:normal;color:#7a6a58;margin-left:1.2mm;font-size:7.6pt}
.ch.alvo{background:#efe3c6}.ch.dur{background:#ece6d8;color:#4b4033}
.fx{margin:0;font-size:8.5pt;line-height:1.36;color:#2b231c}
.fx div{margin:.25mm 0}
.fx i{font-style:normal;font-weight:700;color:#5a3a20;font:700 6.9pt/1 system-ui,sans-serif;text-transform:uppercase;letter-spacing:.04em;margin-right:1mm}
.fx ul{margin:.6mm 0 0;padding-left:3.2mm}
.fx li{all:unset;display:list-item;list-style:disc;margin:.2mm 0;font-size:8.4pt;line-height:1.34}
.fx li::marker{color:var(--rk)}
</style>''')
import re as _re
def cartao2(r,e):
    usos={'Ação':('uso','acao','ação'),'Ação bônus':('bonus','bonus','bônus'),'Reação':('reacao','reacao','reação'),'Passivo (treino)':('bonus','bonus','passivo')}[r['uso']]
    c=[chip(usos[0],usos[1],usos[2],r['uso'])]
    ce=(r.get('custo_extra') or '').strip()
    c.append(chip('chakra','chakra',str(r['custo'])+(' '+e(ce) if ce else ''),'chakra'))
    i,t,_=alcance(r['alcance']); c.append(chip('alc',i,t,'alcance'))
    if r.get('alvos'): c.append(chip('alvo','area' if 'faixa' in r['alvos'] or 'todos' in r['alvos'] else 'alvo',e(r['alvos']),'alvos'))
    m=_re.search(r'contra (Reflexos|Fortitude|Vontade|Percepção)',r.get('ataque',''))
    if m: c.append(chip('def',DEF[m.group(1)],m.group(1),'contra '+m.group(1)))
    d=_re.search(r'\d+d\d+',r.get('acerto',''))
    if d: c.append(chip('dano','dano',d.group(0),'dano'))
    du=r.get('duracao','')
    if du and du.lower()!='instantâneo': c.append(chip('dur','duracao',e(du),'duração'))
    if r['tipo']!='Ninjutsu' and r['elemento'] in ELK:
        k,col=ELK[r['elemento']]; c.append(f'<span class="ch elm" style="background:{col}" title="{r["elemento"]}">{k[0]}</span>')
    if r['controle']=='Árvore': c.append('<span class="ch ctl arvore" title="Controle: treino da árvore">木</span>')
    if r['controle']=='Água': c.append('<span class="ch ctl agua" title="Controle: treino da água">水</span>')
    if r.get('cooperacao',1)>1: c.append(chip('coop','coop',str(r['cooperacao']),'ninjas'))
    lin=[]
    def L(rot,v):
        if v and v.strip() not in('—','-',''): lin.append(f'<div><i>{rot}</i>{e(v)}</div>')
    at=r.get('ataque',''); ev=r.get('evita','')
    if at and at!='—': lin.append(f'<div><i>Ataque</i>{e(at)}'+(f' · <i>Evita</i>{e(ev)}' if ev and ev!='—' else '')+'</div>')
    else: L('Evita',ev)
    L('Acerto',r.get('acerto')); L('Se evitar',r.get('esquivou')); L('Sair',r.get('sair'))
    rg=[x for x in r.get('regras',[]) if x.strip()]
    if rg: lin.append('<ul>'+''.join(f'<li>{e(x)}</li>' for x in rg)+'</ul>')
    kj=f'<span lang="ja">{e(r["kanji"])}</span>' if r.get('kanji') else ''
    return (f'<li style="--rk:{RKC[r["rank"]]}"><div class="jt"><span class="rk" title="rank {r["rank"]}">{r["rank"]}</span>'
            f'<div><b>{e(r["nome"])}</b><span class="tr">{e(r["traducao"])}{kj}</span></div></div>'
            f'<div class="chs">{"".join(c)}</div><div class="fx">{"".join(lin)}</div></li>')
LEGENDA=LEGENDA.replace('''    <div>'''+chip('coop','coop','2','')+'''Ninjas necessários</div>''','''    <div>'''+chip('alvo','alvo','1 alvo','')+'''Alvos</div>
    <div>'''+chip('dur','duracao','3 rodadas','')+'''Duração</div>
    <div>'''+chip('coop','coop','2','')+'''Ninjas necessários</div>''')
