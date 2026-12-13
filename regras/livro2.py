import re
import json,sys,html,collections
from icones import *
sys.stdout.reconfigure(encoding='utf-8')
import os
FIGS={"fogo":5,"genjutsu":4,"taijutsu":6,"invocacao":5,"medico":4}
L,man,dest=sys.argv[1:4]
J=[r for r in json.load(open(L,encoding='utf-8')) if not r.get('excluir')]
for r in J:
    if r['custo']>=5 or r['tipo']=='Invocação': r['controle']='Água'
M=open(man,encoding='utf-8').read().split('\n')
head='\n'.join(M[:M.index('<div class="livro">')+1])
script='\n'.join(M[next(i for i,l in enumerate(M) if l.startswith('</div>') and i>700):])
e=html.escape
RK='EDCBAS'; CAT=['Ataque','Prender','Defesa','Ilusão','Clone','Movimento','Suporte','Cura','Selamento','Invocação','Sensor','Utilidade']
import os as _os
FIG={'fogo':('ninjutsu','Um ninja no centro de um círculo em que fogo, água, vento, raio e pedra giram em volta do corpo','Cinco elementos, um ninja.'),
'taijutsu':('taijutsu','Um ninja num chute giratório, com poeira e uma onda de choque','O corpo como arma.'),
'genjutsu':('genjutsu','O reflexo de um ninja num lago mostra outra paisagem, torcida em espirais','O que se vê nem sempre está lá.'),
'fuinjutsu':('fuinjutsu','Um pergaminho se desenrola no ar, com correntes de tinta em volta de um jarro de ferro','Selar é escrever.'),
'invocacao':('invocacao','Um ninja ajoelhado com a mão no chão, uma serpente gigante sobe da fumaça atrás','Um contrato, um sangue, uma criatura.'),
'medico':('medico','Um ninja ajoelhado ao lado de um ferido, a palma brilhando sobre a ferida','Curar também é combate.'),
'manobras':('manobras','Quatro cópias do mesmo ninja atacam por lados diferentes, cada uma mais apagada que a anterior','Combinar o que já se sabe.'),
'cla':('cla','O portão de pedra de um clã sob uma árvore antiga, antepassados em sombra olham uma criança de olhos brilhantes','Sangue e herança.'),
'criar':('criar','Um ninja à mesa baixa desenha um jutsu entre diagramas de chama, água e raio','Inventar um jutsu.')}
def figura(sid):
    f=FIG.get(sid)
    if not f or not _os.path.exists(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'..','imagens','livro2',f[0]+'.webp')): return ''
    return f'  <figure class="fig"><img src="imagens/livro2/{f[0]}.webp" width="900" height="600" alt="{f[1]}"><figcaption>{f[2]}</figcaption></figure>'
CAPS=[('fogo','火','Estilo Fogo','Katon',lambda r:r['tipo']=='Ninjutsu' and r['elemento']=='Fogo'),
('agua','水','Estilo Água','Suiton',lambda r:r['tipo']=='Ninjutsu' and r['elemento']=='Água'),
('vento','風','Estilo Vento','Fūton',lambda r:r['tipo']=='Ninjutsu' and r['elemento']=='Vento'),
('raio','雷','Estilo Raio','Raiton',lambda r:r['tipo']=='Ninjutsu' and r['elemento']=='Raio'),
('terra','土','Estilo Terra','Doton',lambda r:r['tipo']=='Ninjutsu' and r['elemento']=='Terra'),
('yinyang','陰陽','Yin e Yang','O espírito e o corpo',lambda r:r['tipo']=='Ninjutsu' and r['elemento'] in('Yin','Yang','Yin-Yang')),
('ninjutsu','忍','Ninjutsu sem elemento','Chakra puro, forma e selos',lambda r:r['tipo']=='Ninjutsu'),
('genjutsu','幻','Genjutsu','Ilusões',lambda r:r['tipo']=='Genjutsu'),
('taijutsu','体','Taijutsu','O corpo como arma',lambda r:r['tipo']=='Taijutsu'),
('kenjutsu','剣','Kenjutsu','A lâmina na mão',lambda r:r['tipo']=='Kenjutsu'),
('bukijutsu','武','Bukijutsu','Kunai, shuriken, fios e armas ninja',lambda r:r['tipo']=='Bukijutsu'),
('marionete','傀','Marionetes','Kugutsu no Jutsu',lambda r:r['tipo']=='Marionete'),
('invocacao','召','Invocação','Contratos e criaturas',lambda r:r['tipo']=='Invocação'),
('fuinjutsu','封','Fūinjutsu','Selos e selamentos',lambda r:r['tipo']=='Fūinjutsu'),
('barreira','結','Barreiras','Kekkai',lambda r:r['tipo']=='Barreira'),
('medico','医','Ninjutsu médico','Curar e ferir por dentro',lambda r:r['tipo']=='Ninjutsu médico'),
('espaco','時','Espaço-tempo','Atravessar a distância',lambda r:r['tipo']=='Espaço-tempo')]
CTL={'—':'','Árvore':'木 Árvore','Água':'水 Água'}
def item(r):
    meta=[r['uso'],f"{r['custo']} de chakra" if r['custo'] else 'sem chakra',r['alcance']]
    if r.get('defesa') and r['defesa'] not in('—',''): meta.append('contra '+r['defesa'])
    if r['dano'] not in('—',''): meta.append('dano '+r['dano'])
    if r['tipo']!='Ninjutsu' and r['elemento']!='—': meta.append(r['elemento'])
    if CTL[r['controle']]: meta.append(CTL[r['controle']])
    if r.get('cooperacao',1)>1: meta.append(f"{r['cooperacao']} ninjas")
    jp=' '.join(x for x in [f"<i>{e(r['romaji'])}</i>" if r['romaji'] and r['romaji']!=r['nome_pt'] else '', f"<span lang=\"ja\">{e(r.get('kanji',''))}</span>" if r.get('kanji') else ''] if x)
    return f'<li><span class="rk">{r["rank"]}</span><b>{e(r["nome_pt"])}</b> {jp}<small>{e(" · ".join(meta))}</small>{e(r["efeito"])}</li>'
usados=set();secs=[];sumario=[]
for i,(sid,k,tit,sub,f) in enumerate(CAPS):
    xs=[r for r in J if r['id'] not in usados and f(r)]
    for r in xs: usados.add(r['id'])
    if not xs: continue
    sumario.append(f'<li><a href="#{sid}"><span>{k}</span>{tit} <small>({len(xs)})</small></a></li>')
    s=[f'<section class="pagina" id="{sid}">',f'  <div class="cab"><span class="hanko" lang="ja">{k}</span><div><h2>{tit}</h2><p>{e(sub)} · {len(xs)} jutsus</p></div></div>']
    g=collections.defaultdict(list)
    for r in xs: g[r['categoria']].append(r)
    for c in sorted(g,key=lambda c:CAT.index(c) if c in CAT else 99):
        s.append(f'  <h3>{ic(CATICO.get(c,"c-utilidade"))}{c}</h3>\n  <ul class="jutsus">')
        cs=['    '+cartao2(r,e) for r in sorted(g[c],key=lambda r:(RK.index(r['rank']),r['nome']))]
        if figura(sid) and len(cs)>FIGS.get(sid,3) and not getattr(sys.modules[__name__],'_fz_'+sid,False):
            cs=cs[:FIGS.get(sid,3)]+['  </ul>',figura(sid),'  <ul class="jutsus">']+cs[FIGS.get(sid,3):]; setattr(sys.modules[__name__],'_fz_'+sid,True)
        s+=cs
        s.append('  </ul>')
    s.append('</section>'); secs.append('\n'.join(s))
assert len(usados)==len(J),(len(usados),len(J))
CAPACSS = """<style>.fig img{max-height:200px}
.capa .titulo,.capa .etiqueta,.capa .rodape-capa{z-index:2}
.capa .titulo{top:auto;bottom:11%;left:12%;right:30%}
.capa .painel{position:absolute;inset:0;overflow:hidden}
.capa .painel img.solta{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center bottom}
.capa.azul{background:#3055a4;box-shadow:0 18px 40px #0009,inset 0 0 70px #0a1228aa}
.capa.azul::before{background:linear-gradient(90deg,#0008,#0000 70%);border-right:1px solid #d9c49a33}
.capa.azul::before{z-index:3;width:10%;background:linear-gradient(90deg,#000b,#0000 85%);border-right:1px solid #ffffff2a}
.capa.azul::after{content:"";position:absolute;inset:0;z-index:3;border-radius:inherit;pointer-events:none;box-shadow:inset 0 0 0 1px #ffffff26,inset 0 0 55px #000b,inset 0 -14px 30px #0008}
.capa.azul .costura{z-index:4}
.capa.azul .titulo{text-shadow:0 2px 10px #000a}.capa.azul .titulo small{color:#d9c49a}.capa.azul .titulo h1{color:#efe2c4}
.capa.azul .costura i{background:#d9c49a;box-shadow:inset 0 1px 2px #000}.capa.azul .costura::before,.capa.azul .costura::after,.capa.azul .costura b{background:#d9c49a99}
.capa.azul .rodape-capa{color:#d9c49a}.capa.azul .hanko{color:#efe2c4;border-color:#c9a55a}
.capa.arte{background:#0b0b0c;border-radius:3px 8px 8px 3px;box-shadow:0 18px 40px #000b}
.capa.arte::before{background:linear-gradient(90deg,#000a,#0000 70%);border-right:1px solid #fff2;z-index:3}
.capa.arte img.fundo{position:absolute;inset:0;left:0;bottom:0;width:100%;height:100%;object-fit:cover;object-position:center}
.capa.arte .titulo{z-index:4}.capa.arte .titulo small{color:#d8d4cc}.capa.arte .titulo h1{color:#f4f1ea;text-shadow:0 2px 14px #000}
.capa.arte .etiqueta{z-index:4;background:#0b0b0cdd;color:#f4f1ea;border-color:#f4f1ea;outline-color:#f4f1ea}
.capa.arte .costura{z-index:4}.capa.arte .costura i{background:#cfc9bd;box-shadow:inset 0 1px 2px #000}
.capa.arte .costura::before,.capa.arte .costura::after,.capa.arte .costura b{background:#cfc9bd88}
.capa.arte .rodape-capa{z-index:4;color:#d8d4cc}.capa.arte .hanko{color:#f4f1ea;border-color:#f4f1ea}
</style>"""
css=CSS+CAPACSS
import subprocess
try: _sha=subprocess.run(['git','rev-parse','--short','HEAD'],capture_output=True,text=True,cwd=__import__("os").path.dirname(__import__("os").path.abspath(__file__))).stdout.strip()
except Exception: _sha=''
head=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Ninja Era, Livro II: '+str(len(J))+' jutsus, manobras, regras globais, clãs e criação de jutsus. RPG de mesa de fã no mundo ninja.">',head)
head=head.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="build" content="base '+_sha+'">',1)
head=head.replace('</head>',css+'\n</head>').replace('<div class="livro">',SPRITE+'\n<div class="livro">').replace('<title>Manual do Ninja · Ninja Era</title>','<title>Jutsus · Ninja Era</title>')
CAPA='imagens/livro2/capa.webp' if _os.path.exists(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'..','imagens','livro2','capa.webp')) else 'imagens/capa.webp'
contra=f'''
<footer class="capa arte contra" aria-label="Contracapa">
  <img class="fundo" src="imagens/livro2/contracapa.webp" width="640" height="951" alt="Um ninja de costas, em salto, solta fogo sobre montanhas à noite">
  <div class="rodape-capa"><span>Ninja Era · Livro II</span><span class="hanko" lang="ja" aria-hidden="true">術</span></div>
</footer>
'''
capa=f'''
<header class="capa azul" aria-label="Capa: Jutsus, Livro II de Ninja Era">
  <div class="costura" aria-hidden="true"><i></i><i></i><i></i><i></i><b></b></div>
  <div class="titulo">
    <small>Ninja Era · Livro II</small>
    <h1>Jutsus</h1>
  </div>
  <div class="etiqueta" lang="ja" aria-hidden="true">術の巻</div>
  <div class="painel"><img class="solta" src="{CAPA}" width="800" height="1200" alt="Um ninja agachado estende a mão e solta um dragão de fogo"></div>
  <div class="rodape-capa"><span>{len(J)} jutsus</span><span class="hanko" lang="ja" aria-hidden="true">術</span></div>
</header>

<section class="pagina sumario" id="sumario">
  <div class="cab"><span class="hanko" lang="ja">目次</span><div><h2>Sumário</h2><p>Os jutsus que qualquer ninja pode aprender</p></div></div>
  <ol>
    <li><a href="#ler"><span>序</span>Como ler um jutsu</a></li>
    <li><a href="#globais"><span>則</span>Regras para todos os jutsus</a></li>
    <li><a href="#manobras"><span>技</span>Manobras: combinar o que você já sabe</a></li>
    <li><a href="#cla"><span>血</span>Clãs e Kekkei Genkai</a></li>
    <li><a href="#evolucao"><span>眼</span>Evolução de linhagens</a></li>
    <li><a href="#transplante"><span>移</span>Transplante de Dōjutsu</a></li>
    <li><a href="#byakugo"><span>百</span>Byakugō</a></li>
    <li><a href="#criar"><span>創</span>Criar o seu próprio jutsu</a></li>
    {chr(10).join("    "+x for x in sumario).strip()}
  </ol>
</section>

<section class="pagina" id="ler">
  <div class="cab"><span class="hanko" lang="ja">序</span><div><h2>Como ler um jutsu</h2><p>O que cada linha diz</p></div></div>
  <p>Este livro traz os <b>{len(J)} jutsus</b> que qualquer ninja pode aprender, de todas as obras: mangá, anime, filmes, novels e jogos. Kekkei genkai, dōjutsu e técnicas de clã não vêm em lista: o capítulo Clãs e Kekkei Genkai ensina a montar os seus. Modo sábio, bijū e os Oito Portões ficam para outros livros.</p>
  <p>Os jutsus estão separados por tipo; o ninjutsu, também por elemento. Dentro de cada capítulo, por categoria (ataque, prender, defesa…) e, em cada categoria, do rank mais baixo ao mais alto.</p>
'''+LEGENDA+'''
  <div class="tabela tabrank"><table>
    <tr><th>Rank</th><th>E</th><th>D</th><th>C</th><th>B</th><th>A</th><th>S</th></tr>
    <tr><td>Custo base</td><td>1</td><td>2</td><td>4</td><td>6</td><td>8</td><td>12</td></tr>
    <tr><td>Dano base</td><td>—</td><td>1d6</td><td>2d6</td><td>3d6</td><td>4d6</td><td>6d6</td></tr>
    <tr><td>Grau natural</td><td>1</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td></tr>
  </table></div>
  <div class="nota"><b>Acima do rank:</b> um jutsu acima do rank natural do seu Grau pode ser aprendido e usado, com custo maior e risco (Manual, capítulo nove).</div>
</section>
'''
import os,re
HERE=os.path.dirname(os.path.abspath(__file__))
def md2html(md,sid,kanji,sub):
    L=md.split(chr(10));out=[];i=0;title=''
    def inl(s): return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',html.escape(s))
    while i<len(L):
        l=L[i]
        if l.startswith('# '):
            title=l[2:].strip();out.append(f'  <div class="cab"><span class="hanko" lang="ja">{kanji}</span><div><h2>{inl(title)}</h2><p>{inl(sub)}</p></div></div>')
        elif l.startswith('## '): out.append(f'  <h3>{inl(re.sub(r"^\d+\.\s*","",l[3:].strip()))}</h3>')
        elif l.startswith('### '): out.append(f'  <p><b>{inl(l[4:].strip())}</b></p>')
        elif l.startswith('|'):
            rows=[]
            while i<len(L) and L[i].startswith('|'):
                if not re.match(r'^[|:\-\s]+$',L[i]): rows.append([c.strip() for c in L[i].strip().strip('|').split('|')])
                i+=1
            i-=1
            th=''.join(f'<th>{inl(c)}</th>' for c in rows[0]); tr=''.join('<tr>'+''.join(f'<td>{inl(c)}</td>' for c in r)+'</tr>' for r in rows[1:])
            out.append(f'  <div class="tabela"><table><tr>{th}</tr>{tr}</table></div>')
        elif l.startswith('- '):
            its=[]
            while i<len(L) and L[i].startswith('- '): its.append(L[i][2:].strip());i+=1
            i-=1
            out.append('  <ul class="lista">'+''.join(f'<li>{inl(x)}</li>' for x in its)+'</ul>')
        elif l.strip(): out.append(f'  <p>{inl(l.strip())}</p>')
        i+=1
    if figura(sid): out.insert(1,figura(sid))
    return f'<section class="pagina" id="{sid}">'+chr(10)+chr(10).join(out)+chr(10)+'</section>'
def lemd(n): return open(os.path.join(HERE,n),encoding='utf-8').read()
cri=lemd('criacao-de-jutsus.md').split('## 11.')[0]
cri=re.sub(r'Escopo:.*?(?=Princípio)','Escopo: habilidades dos cinco elementos e de Yin/Yang (seções 1 a 9) e técnicas marciais de Taijutsu, Kenjutsu e Bukijutsu (seção 10). Invocação, kekkei genkai, dōjutsu e Modo Sábio ficam de fora.'+chr(10)+chr(10),cri,flags=re.S)
cri=cri.replace('# Criação de jutsus elementais (aprovado)','# Criar o seu próprio jutsu')
MAN=md2html(lemd('regras-globais.md'),'globais','則','Valem para todas as fichas')+chr(10)+chr(10)+md2html(lemd('manobras.md'),'manobras','技','Combinar o que você já sabe')+chr(10)+chr(10)+md2html(lemd('cla-e-kekkei-genkai.md'),'cla','血','Clãs e kekkei genkai')+chr(10)+chr(10)+''.join(md2html(lemd(n+'.md'),n,k,s)+chr(10)+chr(10) for n,k,s in (('evolucao','眼','Do despertar à forma final'),('transplante','移','Cirurgia, rejeição e Mangekyō Eterno'),('byakugo','百','Treino, reserva e regeneração')))+md2html(cri,'criar','創','Elementos, etapas e usos incomuns')
open(dest,'w',encoding='utf-8').write(head+capa+'\n'+MAN+'\n'+'\n\n'.join(secs)+'\n'+contra+script)
