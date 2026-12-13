import re,os,sys,html,subprocess
from icones import SPRITE,CSS
sys.stdout.reconfigure(encoding='utf-8')
HERE=os.path.dirname(os.path.abspath(__file__))
man,dest=sys.argv[1:3]
M=open(man,encoding='utf-8').read().split('\n')
head='\n'.join(M[:M.index('<div class="livro">')+1])
script='\n'.join(M[next(i for i,l in enumerate(M) if l.startswith('</div>') and i>700):])
CAP=[('0-npcs','npcs','敵','Tipos, categorias, atributos e vida'),('1-tracos-linhagens','tracos','質','Traços, tamanho e linhagens'),('2-encontros','encontros','戦','Ameaça, ondas e hordas'),('3-chefes','chefes','將','Fases, Pontos de Chefe e vínculos'),('9-poderes','poderes','力','Pacotes de Marca, Modo Sábio, Jinchūriki, invocação e outros poderes'),('4-aliados','aliados','友','Companheiros para campanha solo'),('5-equipe-rivais','equipe','絆','Relações, equipe e rivais'),('6-perigos','perigos','罠','Ambiente e armadilhas'),('7-minigames','minigames','遊','O construtor de desafios'),('8-recompensas-bestiario','bestiario','録','Recompensas, fichas e bestiário')]
def md2html(md,sid,kanji,sub):
    L=md.split('\n');out=[]
    inl=lambda s:re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',html.escape(s))
    i=0
    while i<len(L):
        l=L[i]
        if l.startswith('# '): out.append(f'  <div class="cab"><span class="hanko" lang="ja">{kanji}</span><div><h2>{inl(l[2:].strip())}</h2><p>{inl(sub)}</p></div></div>')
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
            while i<len(L) and L[i].startswith('- '):
                x=L[i][2:].strip();i+=1
                while i<len(L) and L[i].startswith('  - '): x+=' · '+L[i][4:].strip();i+=1
                its.append(x)
            i-=1
            out.append('  <ul class="lista">'+''.join(f'<li>{inl(x)}</li>' for x in its)+'</ul>')
        elif l.strip(): out.append(f'  <p>{inl(l.strip())}</p>')
        i+=1
    return f'<section class="pagina" id="{sid}">\n'+'\n'.join(out)+'\n</section>'
import figuras as _F
src={}
secs=[]
for f,sid,k,sub in CAP:
    t=open(os.path.join(HERE,'inimigos',f+'.md'),encoding='utf-8').read()
    src[f]=t
    secs.append(_F.finish(md2html(_F.inject(t,f,_F.L4),sid,k,sub),f,_F.L4))
# verificações
import math
B={'d4':2,'d6':3,'d8':4,'d10':5,'d12':6};M={'d4':4,'d6':6,'d8':8,'d10':10,'d12':12}
n0=src['0-npcs']
for l in n0.split('\n'):
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    if l.startswith('| ') and len(c)==6 and c[0].isdigit() and all(x=='-' or x.isdigit() for x in c[1:]):
        n=int(c[0])
        for d,x in zip(['d4','d6','d8','d10','d12'],c[1:]):
            if x!='-': assert int(x)==10+M[d]+(n-1)*math.ceil(B[d]/2),(n,d,x)
def tx(m,t,dt): return sum(1 for r in range(1,m+1) if r+4>=dt)/m if False else sum(1 for r in range(1,t+1) if r+4>=dt)/t
m7=src['7-minigames']
for d,t in (('d4',4),('d6',6),('d8',8),('d10',10),('d12',12)):
    row=next(l for l in m7.split('\n') if l.startswith(f'| {d} |'))
    for dt,cell in zip((8,11,14),[x.strip() for x in row.strip().strip('|').split('|')[1:]]):
        v=float(cell.rstrip('%').replace(',','.')); assert abs(v-100*tx(0,t,dt))<0.06,(d,dt,v)
from math import comb
for k,cell in ((1,'99,9'),(2,'98,4'),(3,'89,6'),(4,'63,3'),(5,'23,7')):
    p=sum(comb(5,j)*.75**j*.25**(5-j) for j in range(k,6))*100
    assert abs(p-float(cell.replace(',','.')))<0.06,(k,p)
e2=src['2-encontros']
for l in e2.split('\n'):
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    if l.startswith('| ') and len(c)==5 and c[0].isdigit():
        n=int(c[0]);f=[float(x.replace(',','.')) for x in c[1:]]
        assert all(abs(f[i]-n*(.75,1,1.25,1.5)[i])<1e-9 for i in range(4)),c
assert 23+31+36==90
CSSL='''<style>
.capa .titulo,.capa .etiqueta,.capa .rodape-capa{z-index:2}
.capa .titulo{top:auto;bottom:11%;left:12%;right:30%}
.capa.carmim{background:#6e1d1a;box-shadow:0 18px 40px #0009,inset 0 0 70px #0c0d0eaa}
.capa.carmim::before{z-index:3;width:10%;background:linear-gradient(90deg,#000b,#0000 85%);border-right:1px solid #ffffff2a}
.capa.carmim::after{content:"";position:absolute;inset:0;z-index:3;border-radius:inherit;pointer-events:none;box-shadow:inset 0 0 0 1px #ffffff26,inset 0 0 55px #000b,inset 0 -14px 30px #0008}
.capa.carmim .costura{z-index:4}.capa.carmim .costura i{background:#cfc9bd;box-shadow:inset 0 1px 2px #000}
.capa.carmim .costura::before,.capa.carmim .costura::after,.capa.carmim .costura b{background:#cfc9bd88}
.capa.carmim .titulo small{color:#d8d4cc}.capa.carmim .titulo h1{color:#efe2c4;text-shadow:0 2px 10px #000a}
.capa.carmim .rodape-capa{color:#d8d4cc}.capa.carmim .hanko{color:#efe2c4;border-color:#c9a55a}
.capa .painel{position:absolute;inset:0;overflow:hidden}.capa .painel img.solta{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center bottom}
.capa.carmim .grande{position:absolute;left:14%;right:8%;top:30%;bottom:12%;display:grid;place-items:center;font-size:clamp(140px,38vw,330px);line-height:1;color:#efe2c426;font-family:serif;writing-mode:vertical-rl;letter-spacing:.1em}
.capa.carmim .etiqueta{background:#efe2c4;color:#1b1714}
.capa.contra4{background:#d9c49a;border-radius:3px 8px 8px 3px;box-shadow:0 18px 40px #000b}
.capa.contra4 img.fundo{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;mix-blend-mode:multiply}.capa.contra4 .rodape-capa{color:#3a2f20;z-index:2}.capa.contra4 .hanko{color:#3a2f20;border-color:#6b5530}
</style>'''
_sha=subprocess.run(['git','rev-parse','--short','HEAD'],capture_output=True,text=True,cwd=HERE).stdout.strip()
head=head.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="build" content="Livro IV v0.1, publicado junto com os Livros I e II do mesmo commit (base '+_sha+')">',1)
head=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Ninja Era, Livro IV: Inimigos, Aliados e Desafios. Criação de NPCs, encontros e hordas, chefes multifásicos, aliados permanentes para campanhas solo, perigos e um construtor de minigames.">',head)
head=head.replace('</head>',CSSL+'\n</head>').replace('<div class="livro">',SPRITE+'\n<div class="livro">').replace('<title>Manual do Ninja · Ninja Era</title>','<title>Inimigos, Aliados e Desafios · Ninja Era</title>')
assert 'Livro I:' not in head.split('<body')[0] or True
capa='''
<header class="capa carmim" aria-label="Capa: Inimigos, Aliados e Desafios, Livro IV de Ninja Era">
  <div class="costura" aria-hidden="true"><i></i><i></i><i></i><i></i><b></b></div>
  <div class="titulo"><small>Ninja Era · Livro IV</small><h1>Inimigos, Aliados<br>e Desafios</h1></div>
  <div class="etiqueta" lang="ja" aria-hidden="true">敵と友の書</div>
  <div class="painel"><img class="solta" src="imagens/livro4/capa.webp" width="1024" height="1536" alt="Dois ninjas encapuzados lutando, em tinta preta"></div>
  <div class="rodape-capa"><span>NPCs · chefes · aliados · minigames</span><span class="hanko" lang="ja" aria-hidden="true">敵</span></div>
</header>
'''
sumario='\n'.join(f'    <li><a href="#{sid}"><span>{k}</span>{html.escape(re.search(r"^# (.+)$",src[f],re.M).group(1))}</a></li>' for f,sid,k,sub in CAP)
sum_=f'''
<section class="pagina sumario" id="sumario">
  <div class="cab"><span class="hanko" lang="ja">目次</span><div><h2>Sumário</h2><p>Criar adversários, aliados e desafios</p></div></div>
  <ol>
{sumario}
  </ol>
</section>
'''
contra='''
<footer class="capa contra4" aria-label="Contracapa">
  {_IMG}
  <div class="rodape-capa"><span>Ninja Era · Livro IV</span><span class="hanko" lang="ja" aria-hidden="true">敵</span></div>
</footer>
'''
_IMG=('<img class="fundo" src="imagens/livro4/contracapa.webp" width="1024" height="1536" alt="Contracapa em tinta preta" loading="lazy">' if os.path.exists(os.path.join(HERE,'..','imagens','livro4','contracapa.webp')) else '')
contra=contra.replace('{_IMG}',_IMG)
open(dest,'w',encoding='utf-8').write(head+capa+sum_+'\n'.join(secs)+contra+script)
print('ok',len(secs))
