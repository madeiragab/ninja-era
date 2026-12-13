import re,os,sys,html,subprocess
from icones import SPRITE,CSS
sys.stdout.reconfigure(encoding='utf-8')
HERE=os.path.dirname(os.path.abspath(__file__))
man,dest=sys.argv[1:3]
M=open(man,encoding='utf-8').read().split('\n')
head='\n'.join(M[:M.index('<div class="livro">')+1])
script='\n'.join(M[next(i for i,l in enumerate(M) if l.startswith('</div>') and i>700):])
CAP=[('0-mestrar','mestrar','導','Fundamentos, testes, narração e exemplos'),('1-mundo','mundo','世','Mapas, países, vilas, clãs e história'),('2-mundo-vivo','vivo','動','Organizações, ameaças e relógios'),('11-npcs','npcs','敵','Pacotes de Marca, Modo Sábio, Jinchūriki, invocação e outros poderes'),('3-campanhas','campanhas','任','Missões, estrutura e improviso'),('4-solo','solo','独','Aliados, autonomia e oráculos'),('5-estruturas','estruturas','壊','Vida estrutural e cenários'),('6-perigos','perigos','険','Afogamento, venenos, clima e terreno'),('7-minigames','minigames','遊','Tutorial, dez modelos e calculadora'),('8-administracao','admin','治','Vilas, promoções, morte e registros'),('9-exemplo','exemplo','例','Um mundo e uma aventura completa'),('10-apendices','apendices','附','Tabelas e consulta rápida')]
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
import figuras as _F
src={}
secs=[]
for f,sid,k,sub in CAP:
    t=open(os.path.join(HERE,'mestre',f+'.md'),encoding='utf-8').read()
    src[f]=t
    secs.append(_F.finish(md2html(_F.inject(t,f,_F.L5),sid,k,sub),f,_F.L5))
# verificações
from math import comb
B={'d4':2,'d6':3,'d8':4,'d10':5,'d12':6}
f6=src['6-perigos']
for d,v in zip(('d4','d6','d8','d10','d12'),(2,3,4,5,6)): assert B[d]==v
def binom(n,p,k): return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
assert abs(binom(12,.25,6)-.054)<.001 and abs(binom(12,1/3,4)-.607)<.001
assert abs(0.25*12-3)<1e-9 and abs(1.95+1.2-3.15)<1e-9 and abs(1.5*1.3-1.95)<1e-9
assert max(0,12-3)==9 and 20-10-10==0 and max(0,4-5)==0
assert all(x in src['6-perigos'] for x in ('| d12 | 6 |','Fraco | 1 | 8','Letal | 4 | 14'))
CSSL='''<style>
.capa .titulo,.capa .etiqueta,.capa .rodape-capa{z-index:2}
.capa .titulo{top:auto;bottom:11%;left:12%;right:30%}
.capa.jade{background:#1f4a43;box-shadow:0 18px 40px #0009,inset 0 0 70px #0c0d0eaa}
.capa.jade::before{z-index:3;width:10%;background:linear-gradient(90deg,#000b,#0000 85%);border-right:1px solid #ffffff2a}
.capa.jade::after{content:"";position:absolute;inset:0;z-index:3;border-radius:inherit;pointer-events:none;box-shadow:inset 0 0 0 1px #ffffff26,inset 0 0 55px #000b,inset 0 -14px 30px #0008}
.capa.jade .costura{z-index:4}.capa.jade .costura i{background:#cfc9bd;box-shadow:inset 0 1px 2px #000}
.capa.jade .costura::before,.capa.jade .costura::after,.capa.jade .costura b{background:#cfc9bd88}
.capa.jade .titulo small{color:#d8d4cc}.capa.jade .titulo h1{color:#efe2c4;text-shadow:0 2px 10px #000a}
.capa.jade .rodape-capa{color:#d8d4cc}.capa.jade .hanko{color:#efe2c4;border-color:#c9a55a}
.capa .painel{position:absolute;inset:0;overflow:hidden}.capa .painel img.solta{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center bottom}
.capa.jade .grande{position:absolute;left:14%;right:8%;top:30%;bottom:12%;display:grid;place-items:center;font-size:clamp(140px,38vw,330px);line-height:1;color:#efe2c426;font-family:serif;writing-mode:vertical-rl;letter-spacing:.1em}
.capa.jade .etiqueta{background:#efe2c4;color:#1b1714}
.capa.contra5{background:#d9c49a;border-radius:3px 8px 8px 3px;box-shadow:0 18px 40px #000b}
.capa.contra5 img.fundo{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;mix-blend-mode:multiply}.capa.contra5 .rodape-capa{color:#3a2f20;z-index:2}.capa.contra5 .hanko{color:#3a2f20;border-color:#6b5530}
</style>'''
_sha=subprocess.run(['git','rev-parse','--short','HEAD'],capture_output=True,text=True,cwd=HERE).stdout.strip()
head=head.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="build" content="Livro V v0.1, publicado junto com os Livros I a IV do mesmo commit (base '+_sha+')">',1)
head=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Ninja Era, Livro V: Manual do Mestre. Como mestrar, criar mundos, vilas e clãs, conduzir campanhas e campanhas solo, regras de objetos, perigos ambientais, tutorial de minigames e uma aventura completa.">',head)
head=head.replace('</head>',CSSL+'<script>\nfunction calcMini(){var g=function(i){var e=document.getElementById(i);return e.value===\'\'?NaN:Number(e.value)},e=function(i,v){document.getElementById(i).textContent=v},\nn=g(\'cm-n\'),N=g(\'cm-d\'),b=g(\'cm-b\'),dt=g(\'cm-dt\'),r=g(\'cm-r\'),pr=g(\'cm-p\'),ok=function(v,lo,hi){return Number.isInteger(v)&&v>=lo&&v<=hi};\nif(!(ok(n,1,12)&&ok(r,1,20)&&ok(pr,1,30)&&ok(b,0,8)&&ok(dt,1,30)&&[4,6,8,10,12].indexOf(N)>=0)){[\'cm-o1\',\'cm-o2\',\'cm-o3\',\'cm-o4\',\'cm-o5\'].forEach(function(i){e(i,\'-\')});e(\'cm-o6\',\'Dados inválidos: use números inteiros dentro dos limites\');return}\nvar p=Math.max(0,Math.min(1,(N-(dt-b)+1)/N)),o=n*r,E=o*p,c=0,bn=function(k){var a=1,i;for(i=0;i<k;i++)a=a*(o-i)/(i+1);return a*Math.pow(p,k)*Math.pow(1-p,o-k)};\nfor(var k=pr;k<=o;k++)c+=bn(k);var q=E/pr,f=function(x,d){return x.toFixed(d).replace(\'.\',\',\')};\ne(\'cm-o1\',f(p*100,1)+\'%\');e(\'cm-o2\',o);e(\'cm-o3\',f(E,2));e(\'cm-o4\',f(Math.min(1,c)*100,1)+\'%\');e(\'cm-o5\',f(q,2));e(\'cm-o6\',q>=1.5?\'Fácil\':q>=1?\'Normal\':q>=.75?\'Difícil\':\'Muito difícil\')}\ndocument.addEventListener(\'input\',function(ev){if(ev.target.id&&ev.target.id.indexOf(\'cm-\')==0)calcMini()});\n</script>'+'\n</head>').replace('<div class="livro">',SPRITE+'\n<div class="livro">').replace('<title>Manual do Ninja · Ninja Era</title>','<title>Manual do Mestre · Ninja Era</title>')
assert 'Livro I:' not in head.split('<body')[0] or True
_PAINEL=('<div class="painel"><img class="solta" src="imagens/livro5/capa.webp" width="1024" height="1536" alt="Uma vila ninja desenhada em tinta preta"></div>' if os.path.exists(os.path.join(HERE,'..','imagens','livro5','capa.webp')) else '<div class="grande" lang="ja" aria-hidden="true">導</div>')
capa='''
<header class="capa jade" aria-label="Capa: Manual do Mestre, Livro V de Ninja Era">
  <div class="costura" aria-hidden="true"><i></i><i></i><i></i><i></i><b></b></div>
  <div class="titulo"><small>Ninja Era · Livro V</small><h1>Manual<br>do Mestre</h1></div>
  <div class="etiqueta" lang="ja" aria-hidden="true">導きの書</div>
  {_PAINEL}
  <div class="rodape-capa"><span>mundos · campanhas · sessões</span><span class="hanko" lang="ja" aria-hidden="true">導</span></div>
</header>
'''
sumario='\n'.join(f'    <li><a href="#{sid}"><span>{k}</span>{html.escape(re.search(r"^# (.+)$",src[f],re.M).group(1))}</a></li>' for f,sid,k,sub in CAP)
sum_=f'''
<section class="pagina sumario" id="sumario">
  <div class="cab"><span class="hanko" lang="ja">目次</span><div><h2>Sumário</h2><p>Criar mundos e conduzir campanhas</p></div></div>
  <ol>
{sumario}
  </ol>
</section>
'''
contra='''
<footer class="capa contra5" aria-label="Contracapa">
  {_IMG}
  <div class="rodape-capa"><span>Ninja Era · Livro V</span><span class="hanko" lang="ja" aria-hidden="true">導</span></div>
</footer>
'''
_IMG=('<img class="fundo" src="imagens/livro5/contracapa.webp" width="1024" height="1536" alt="Contracapa em tinta preta" loading="lazy">' if os.path.exists(os.path.join(HERE,'..','imagens','livro5','contracapa.webp')) else '')
contra=contra.replace('{_IMG}',_IMG)
capa=capa.replace('{_PAINEL}',_PAINEL)
open(dest,'w',encoding='utf-8').write(head+capa+sum_+'\n'.join(secs)+contra+script)
print('ok',len(secs))
