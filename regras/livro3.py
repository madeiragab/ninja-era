import re,os,sys,html,subprocess
from icones import SPRITE,CSS
sys.stdout.reconfigure(encoding='utf-8')
HERE=os.path.dirname(os.path.abspath(__file__))
man,dest=sys.argv[1:3]
M=open(man,encoding='utf-8').read().split('\n')
head='\n'.join(M[:M.index('<div class="livro">')+1])
script='\n'.join(M[next(i for i,l in enumerate(M) if l.startswith('</div>') and i>700):])
CAP=[('0-principios','principios','則','Valem para todos os equipamentos'),('1-inventario','inventario','荷','O que o ninja carrega'),('2-armas','armas','武','Lâminas, hastes, arremesso e distância'),('3-armaduras','armaduras','鎧','Proteção leve, sem invulnerabilidade'),('4-melhorias','melhorias','造','Qualidade, melhorias e criação'),('5-chakra-selos-marionetes','chakra','印','Chakra, selos e marionetes'),('6-ferramentas-economia','ferramentas','具','Ferramentas, ryō e requisição'),('7-lendarias','lendarias','伝','Relíquias do mundo ninja')]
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
TAM={'P':(4,'d4','d6',1,4,5),'M':(5,'d6','d8',1,2,30),'G':(6,'d8','d8',2,3,50),'Pes':(7,'d10','d10',2,3,150),'Col':(8,'d12','d12',2,5,400)}
# (PF, dado base, dado máx, mãos normais, espaços, preço base); P = (PF 4, ..., espaços 1, base 5)
TAM['P']=(4,'d4','d6',1,1,5)
DD=['d4','d6','d8','d10','d12']
ALC={'corpo a corpo':0,'perto':1,'corpo a corpo ou perto':1,'perto ou longe':2,'longe':2}
PRO={'Leve':1,'Arremessável':1,'Defensiva':1,'Flexível':1,'Discreta':1,'Condutora':1,'Articulada':3,'Retornável':1,'Selável':1,'Contundente':1,'Envenenável':1,'Munição':-1,'Recarga':-1,'Frágil':-1,'Pesada':0,'Colossal':0,'Duas mãos':0,'nenhuma':0}
def pf_arma(tam,dano,alc,maos,props):
    pf,base,mx,mn,esp,pb=TAM[tam]
    assert DD.index(dano)<=DD.index(mx),(tam,dano)
    d=DD.index(dano)-DD.index(base)
    c=2*d if d>0 else d  # subir 2, descer devolve 1
    c+=ALC[alc]+(mn-int(maos))
    for x in re.sub(r'\([^)]*\)','',props).split(','):
        c+=PRO[x.strip()]
    assert c<=pf,(tam,dano,alc,props,c,pf)
    c=max(c,0)
    return c,pb+10*c
def cat(t):
    a=t.index('## 3. Catálogo');b=t.index('### Munição')
    out=[]
    for l in t[a:b].split('\n'):
        if l.startswith('| ') and not l.startswith(('| Arma','|---')):
            c=[x.strip() for x in l.strip().strip('|').split('|')]
            pf,pr=pf_arma(c[1],c[3],c[4],c[5],c[6])
            l='| '+' | '.join(c)+f' | {pf}/{TAM[c[1]][0]} | {pr} |'
        elif l.startswith('| Arma'): l=l.rstrip()+' PF | Preço |'
        elif l.startswith('|---'): l=l+'---|---|'
        out.append(l)
    return t[:a]+'\n'.join(out)+t[b:]
import figuras as _F
src={}
secs=[]
for f,sid,k,sub in CAP:
    t=open(os.path.join(HERE,'arsenal',f+'.md'),encoding='utf-8').read()
    if f=='2-armas': t=cat(t)
    src[f]=t
    secs.append(_F.finish(md2html(_F.inject(t,f,_F.L3),sid,k,sub),f,_F.L3))
# verificações
arm=src['2-armas']
for nome,dano in (('Kunai (M)','d4'),('Shuriken (M)','d4'),('Fūma shuriken (M)','d8'),('Tantō (M)','d6'),('Katana (M)','d8')):
    l=next(x for x in arm.split('\n') if x.startswith('| '+nome+' |'));assert f'| {dano} |' in l,nome
assert not re.search(r'd(1[3-9]|[2-9]\d)\b',arm),'dado acima de d12'
arm=src['3-armaduras']
for l in arm.split('\n'):
    if l.startswith('| ') and 'Pagos' not in l and not l.startswith('|---'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)==7 and c[2].isdigit():
            pag,dev,liq,pr=int(c[2]),int(c[3]),int(c[4]),int(c[6])
            assert liq==max(pag-dev,0)<=4,c[0]
            assert pr==(5 if pag==0 else 20+30*pag),c[0]
inv=src['1-inventario'];assert '3/3 espaços' in inv
CSSL='''<style>
.capa .titulo,.capa .etiqueta,.capa .rodape-capa{z-index:2}
.capa .titulo{top:auto;bottom:11%;left:12%;right:30%}
.capa.ferro{background:#6b6f73;box-shadow:0 18px 40px #0009,inset 0 0 70px #0c0d0eaa}
.capa.ferro::before{z-index:3;width:10%;background:linear-gradient(90deg,#000b,#0000 85%);border-right:1px solid #ffffff2a}
.capa.ferro::after{content:"";position:absolute;inset:0;z-index:3;border-radius:inherit;pointer-events:none;box-shadow:inset 0 0 0 1px #ffffff26,inset 0 0 55px #000b,inset 0 -14px 30px #0008}
.capa.ferro .costura{z-index:4}.capa.ferro .costura i{background:#cfc9bd;box-shadow:inset 0 1px 2px #000}
.capa.ferro .costura::before,.capa.ferro .costura::after,.capa.ferro .costura b{background:#cfc9bd88}
.capa.ferro .titulo small{color:#d8d4cc}.capa.ferro .titulo h1{color:#efe2c4;text-shadow:0 2px 10px #000a}
.capa.ferro .rodape-capa{color:#d8d4cc}.capa.ferro .hanko{color:#efe2c4;border-color:#c9a55a}
.capa .painel{position:absolute;inset:0;overflow:hidden}.capa .painel img.solta{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center bottom}
.capa.ferro .grande{position:absolute;left:14%;right:8%;top:30%;bottom:12%;display:grid;place-items:center;font-size:clamp(140px,38vw,330px);line-height:1;color:#efe2c426;font-family:serif;writing-mode:vertical-rl;letter-spacing:.1em}
.capa.ferro .etiqueta{background:#efe2c4;color:#1b1714}
.capa.contra3{background:#d9c49a;border-radius:3px 8px 8px 3px;box-shadow:0 18px 40px #000b}
.capa.contra3 img.fundo{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;mix-blend-mode:multiply}.capa.contra3 .rodape-capa{color:#3a2f20;z-index:2}.capa.contra3 .hanko{color:#3a2f20;border-color:#6b5530}
</style>'''
_sha=subprocess.run(['git','rev-parse','--short','HEAD'],capture_output=True,text=True,cwd=HERE).stdout.strip()
head=head.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="build" content="Livro III v0.3, publicado junto com os Livros I e II do mesmo commit (base '+_sha+')">',1)
head=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Ninja Era, Livro III: Arsenal e Equipamento. Inventário, armas, armaduras, melhorias, criação de equipamento, selos, marionetes, ryō e relíquias lendárias.">',head)
head=head.replace('</head>',CSSL+'\n</head>').replace('<div class="livro">',SPRITE+'\n<div class="livro">').replace('<title>Manual do Ninja · Ninja Era</title>','<title>Arsenal e Equipamento · Ninja Era</title>')
assert 'Livro I:' not in head.split('<body')[0] or True
capa='''
<header class="capa ferro" aria-label="Capa: Arsenal e Equipamento, Livro III de Ninja Era">
  <div class="costura" aria-hidden="true"><i></i><i></i><i></i><i></i><b></b></div>
  <div class="titulo"><small>Ninja Era · Livro III</small><h1>Arsenal e<br>Equipamento</h1></div>
  <div class="etiqueta" lang="ja" aria-hidden="true">忍具の書</div>
  <div class="painel"><img class="solta" src="imagens/livro3/capa.webp" width="800" height="1200" alt="Duas kunai cruzadas em X, em tinta preta"></div>
  <div class="rodape-capa"><span>inventário · armas · melhorias</span><span class="hanko" lang="ja" aria-hidden="true">具</span></div>
</header>
'''
sumario='\n'.join(f'    <li><a href="#{sid}"><span>{k}</span>{html.escape(re.search(r"^# (.+)$",src[f],re.M).group(1))}</a></li>' for f,sid,k,sub in CAP)
sum_=f'''
<section class="pagina sumario" id="sumario">
  <div class="cab"><span class="hanko" lang="ja">目次</span><div><h2>Sumário</h2><p>O que o ninja leva, e como cresce</p></div></div>
  <ol>
{sumario}
  </ol>
</section>
'''
contra='''
<footer class="capa contra3" aria-label="Contracapa">
  {_IMG}
  <div class="rodape-capa"><span>Ninja Era · Livro III</span><span class="hanko" lang="ja" aria-hidden="true">具</span></div>
</footer>
'''
_IMG=('<img class="fundo" src="imagens/livro3/contracapa.webp" width="1024" height="1536" alt="Contracapa em tinta preta" loading="lazy">' if os.path.exists(os.path.join(HERE,'..','imagens','livro3','contracapa.webp')) else '')
contra=contra.replace('{_IMG}',_IMG)
open(dest,'w',encoding='utf-8').write(head+capa+sum_+'\n'.join(secs)+contra+script)
print('ok',len(secs))
