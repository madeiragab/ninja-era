import re,os,sys,html,subprocess
from icones import SPRITE,CSS
sys.stdout.reconfigure(encoding='utf-8')
HERE=os.path.dirname(os.path.abspath(__file__))
man,dest=sys.argv[1:3]
M=open(man,encoding='utf-8').read().split('\n')
head='\n'.join(M[:M.index('<div class="livro">')+1])
script='\n'.join(M[next(i for i,l in enumerate(M) if l.startswith('</div>') and i>700):])
def md2html(md,sid,kanji,sub):
    L=md.split('\n');out=[]
    inl=lambda s:re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',html.escape(s))
    i=0
    while i<len(L):
        l=L[i]
        if l.startswith('# '): out.append(f'  <div class="cab"><span class="hanko" lang="ja">{kanji}</span><div><h2>{inl(l[2:].strip())}</h2><p>{inl(sub)}</p></div></div>')
        elif l.startswith('## '): out.append(f'  <h3>{inl(l[3:].strip())}</h3>')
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
            while i<len(L) and L[i].startswith('- '):
                x=L[i][2:].strip();i+=1
                while i<len(L) and L[i].startswith('  - '): x+=' · '+L[i][4:].strip();i+=1
                its.append(x)
            i-=1
            out.append('  <ul class="lista">'+''.join(f'<li>{inl(x)}</li>' for x in its)+'</ul>')
        elif l.strip(): out.append(f'  <p>{inl(l.strip())}</p>')
        i+=1
    return f'<section class="pagina" id="{sid}">\n'+'\n'.join(out)+'\n</section>'
def _sec(f):
    parts=re.split(r'(?m)^(?=## \d+\. )',open(os.path.join(HERE,'extra',f),encoding='utf-8').read())[1:]
    return {int(re.match(r'## (\d+)\.',x).group(1)):x for x in parts}
SS={'s':_sec('senjutsu.md'),'b':_sec('biju.md'),'i':_sec('invocacoes.md'),'n':_sec('npcs.md'),'h':_sec('hachimon.md'),'e':_sec('evolucao.md'),'y':_sec('byakugo.md'),'t':_sec('transplante.md')}
assert sorted(SS['s'])==list(range(1,16)) and sorted(SS['b'])==list(range(1,51)) and sorted(SS['i'])==list(range(1,31)) and sorted(SS['n'])==list(range(1,9)) and sorted(SS['h'])==list(range(1,29)) and sorted(SS['e'])==list(range(1,9)) and sorted(SS['y'])==list(range(1,6)) and sorted(SS['t'])==list(range(1,6))
CAP=[('Energia Natural','energia','気','Capacidade, absorção e concentração','s',[1]),
('Transformações e Potencialização','transformacoes','変','Quatro patamares, ativação e Senjutsu','s',[2,3]),
('Modo Sábio','sabio','仙','Aprendizado, poderes e Clones Sábios','s',[4,5,6]),
('Marca da Maldição','marca','印','Aplicação, esgotamento, Refluxo e criação','s',[7,8,9,10,11,12]),
('Interações e consulta (Senjutsu)','consulta','表','Limites gerais, tabelas e registro','s',[13,14,15]),
('Bijū: regras e fichas','biju','尾','Estados, nove fichas, capacidades e elementos','b',[1,2,3,4,5]),
('Derrota, selamento e extração','selamento','封','Minigames, qualidade do selo e renascimento','b',[6,7,8,9,10]),
('Jinchūriki e vazamento','jinchuriki','人','Benefícios, gatilhos, patamares e chakra liberado','b',[11,12,13,14,15,16]),
('Descontrole e encerramento','contencao','抑','Comportamento, intervenção, desfecho e libertação','b',[17,18,19]),
('Autodomínio, relacionamento e domínio','dominio','心','Desafio do Eu, aproximação, subjugação e cooperação','b',[20,21,22,23,24,25]),
('RAB e transformações','rab','変','Reserva, limites de acesso, potencialização e Níveis','b',[26,27,28,29,30,31,32,33,34]),
('Técnicas, consulta e registro (Bijū)','consulta2','録','Treinamento, peculiaridades, técnicas, tabelas e registro','b',[35,36,37,38,39,40]),
('Regeneração e danos das formas','regen','癒','Regeneração por turno e o que as transformações controladas não ferem','b',[41,42]),
('Origem e criador de Bijū','novabiju','創','Árvore Divina, caudas, atributos, peculiaridades, técnicas e exemplo','b',[43,44,45,46,47,48,49,50]),
('Oito Portões: abertura e desgaste','portoes','門','Aprendizado, ativação, amplificações, desgaste e consequências','h',[1,2,3,4,5,6,7]),
('Oito Portões: técnicas dos portões','tecportoes','拳','Particularidades, técnicas exclusivas e Formação dos Oito Portões','h',[8,9,10,11,12,13,14,15,16]),
('Oito Portões: criador de técnicas','criaportoes','創','Orçamento, núcleos, dano, alcance, condições e aprendizado','h',[17,18,19,20,21,22,23,24]),
('Oito Portões: exemplos e consulta','conportoes','録','Exemplos, proibições, compatibilidade e registro','h',[25,26,27,28]),
('Evolução de linhagens','evolucao','眼','Do despertar à forma final, para qualquer Kekkei Genkai','e',[1,2,3,4,5,6,7,8]),
('Transplante de Dōjutsu','transplante','移','Cirurgia, compatibilidade, rejeição e Mangekyō Eterno','t',[1,2,3,4,5]),
('Byakugō: Selo da Força de Cem','byakugo','百','Treino, reserva, liberação, regeneração e preço','y',[1,2,3,4,5]),
('Contratos e Kuchiyose','contratos','契','Regras gerais, contratos e a técnica de invocação','i',[1,2,3]),
('Categorias, ações e chakra','categorias','類','Seis categorias, economia de ações, limites e reserva própria','i',[4,5,6]),
('Vínculo e cooperação','vinculo','絆','Duração, derrota, relacionamento, obediência e aproximação','i',[7,8,9,10,11]),
('Criador de invocações','criador','造','Invocação Reversa, orçamento, funções, traços e técnicas','i',[12,13,14,15,16,17,18,19]),
('Capacidades, montaria e evolução','capacidades','技','Modelos de técnicas, transporte e marcos de evolução','i',[20,21,22,23,24]),
('Famílias e exemplos','familias','族','Dez famílias, fichas completas e contratos originais','i',[25,26,27]),
('Interações, consulta e ficha (Invocações)','consulta3','録','Outros sistemas, tabelas e ficha de invocação','i',[28,29,30]),
('NPCs e chefes: modo compacto','npcs','敵','Pacotes de Marca, Modo Sábio, Jinchūriki e Invocação para NPCs e chefes','n',[1,2,3,4,5,6,7,8])]
import visual6 as V
secs=[];src={}
for titulo,sid,k,sub,w,ns in CAP:
    md=f'# {titulo}\n\n'+'\n'.join(SS[w][n].strip()+'\n' for n in ns)
    src[sid]=md
    secs.append(V.finish(md2html(V.prep(md,sid),sid,k,sub),sid))
# verificações dos números do capítulo
Vg={'d4':4,'d6':6,'d8':8,'d10':10,'d12':12}
assert all(min(Vg[a],Vg[b])==v for a,b,v in (('d4','d12',4),('d8','d10',8),('d12','d12',12),('d6','d4',4)))
assert 'Clones máximos' in src['sabio'] and '14 sucessos' in src['sabio'] and 3+3+3+5==14
assert src['marca'].count('PMa')>10
assert 2*1+12==14 and 2*12+12==36 and (14+36)//2==25 and [1+i for i in range(9)]==list(range(1,10)) and 4+4+4+4+8+8==32 and sum(range(1,10))==45
assert 'Kurama' in src['biju'] and '12 + 2d12 meses' in src['selamento'] and 'Libertação completa' in src['contencao']
_PV={'I':(8,6,7,2,2,3),'II':(16,12,13,4,4,5),'III':(28,21,23,8,8,10),'IV':(42,32,34,12,12,15),'V':(62,47,50,18,18,23),'VI':(90,68,72,24,24,30)}
import math
for _c,(b,ap,su,cb,ca,cs) in _PV.items():
    assert math.ceil(b*.75)==ap and math.ceil(b*.8)==su and cb==ca and math.ceil(cb*1.25)==cs,_c
assert 'Domínio da técnica' in src['contratos'] and 'Categoria' in src['categorias']
CSSL='''<style>
.capa .titulo,.capa .etiqueta,.capa .rodape-capa{z-index:2}
.capa .titulo{top:auto;bottom:11%;left:12%;right:30%}
.capa.ouro{background:#8a6a2a;box-shadow:0 18px 40px #0009,inset 0 0 70px #0c0d0eaa}
.capa.ouro::before{z-index:3;width:10%;background:linear-gradient(90deg,#000b,#0000 85%);border-right:1px solid #ffffff2a}
.capa.ouro::after{content:"";position:absolute;inset:0;z-index:3;border-radius:inherit;pointer-events:none;box-shadow:inset 0 0 0 1px #ffffff26,inset 0 0 55px #000b,inset 0 -14px 30px #0008}
.capa.ouro .costura{z-index:4}.capa.ouro .costura i{background:#f3ead4;box-shadow:inset 0 1px 2px #000}
.capa.ouro .costura::before,.capa.ouro .costura::after,.capa.ouro .costura b{background:#f3ead488}
.capa.ouro .titulo small{color:#fff}.capa.ouro .titulo h1{color:#fff;text-shadow:0 2px 10px #000a}
.capa.ouro .rodape-capa{color:#fff}.capa.ouro .hanko{color:#fff;border-color:#fff}
.capa .painel{position:absolute;inset:0;overflow:hidden}.capa .painel img.solta{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center bottom}
.capa.ouro .etiqueta{background:#f7efdc;color:#1b1714}
.capa.contrax{background:#d9c49a;border-radius:3px 8px 8px 3px;box-shadow:0 18px 40px #000b}
.capa.contrax img.fundo{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;mix-blend-mode:multiply}.capa.contrax .rodape-capa{color:#3a2f20;z-index:2}.capa.contrax .hanko{color:#3a2f20;border-color:#6b5530}
</style>'''
_sha=subprocess.run(['git','rev-parse','--short','HEAD'],capture_output=True,text=True,cwd=HERE).stdout.strip()
head=head.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="build" content="Livro Extra v1.7, publicado junto com os Livros I a V do mesmo commit (base '+_sha+')">',1)
head=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Ninja Era, Livro Extra: Energia Natural, Senjutsu, Marca da Maldição, Bijū e Jinchūriki.">',head)
head=re.sub(r'<title>[^<]*</title>','<title>Livro Extra · Ninja Era</title>',head)
head=head.replace('</head>',CSSL+V.CSSV+'</head>')
_E=lambda n:os.path.exists(os.path.join(HERE,'..','imagens','extra',n))
_PAINEL='<div class="painel"><img class="solta" src="imagens/extra/capa.webp" width="1024" height="1536" alt="Uma marca da maldição desenhada em tinta preta"></div>' if _E('capa.webp') else ''
capa='''
<header class="capa ouro" aria-label="Capa: Livro Extra de Ninja Era">
  <div class="costura" aria-hidden="true"><i></i><i></i><i></i><i></i><b></b></div>
  <div class="titulo"><small>Ninja Era · Extra</small><h1>Livro<br>Extra</h1></div>
  <div class="etiqueta" lang="ja" aria-hidden="true">秘伝</div>
  {_PAINEL}
  <div class="rodape-capa"><span>senjutsu · bijū · invocações · npcs · portões · linhagens</span><span class="hanko" lang="ja" aria-hidden="true">秘</span></div>
</header>
'''.replace('{_PAINEL}',_PAINEL)
sumario='\n'.join(f'    <li><a href="#{sid}"><span>{k}</span>{html.escape(t)}</a></li>' for t,sid,k,sub,w,ns in CAP)
sum_=f'''
<section class="pagina sumario" id="sumario">
  <div class="cab"><span class="hanko" lang="ja">目次</span><div><h2>Sumário</h2><p>Senjutsu, Marca da Maldição e Bijū</p></div></div>
  <ol>
{sumario}
  </ol>
</section>
'''
_IMG='<img class="fundo" src="imagens/extra/contracapa.webp" width="1024" height="1536" alt="Contracapa em tinta preta" loading="lazy">' if _E('contracapa.webp') else ''
contra='''
<footer class="capa contrax" aria-label="Contracapa">
  {_IMG}
  <div class="rodape-capa"><span>Ninja Era · Livro Extra</span><span class="hanko" lang="ja" aria-hidden="true">秘</span></div>
</footer>
'''.replace('{_IMG}',_IMG)
_a="t.classList.contains('cab'))leva";assert _a in script;script=script.replace(_a,"t.classList.contains('cab')||t.tagName==='ASIDE')leva")
open(dest,'w',encoding='utf-8').write(head+capa+sum_+'\n'.join(secs)+contra+script)
print('ok',len(secs))
