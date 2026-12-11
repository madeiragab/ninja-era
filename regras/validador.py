"""Valida as fichas do Livro II. Uso: python regras/validador.py regras/jutsus-livro2.json
Sai com 1 se achar erro; avisos (revisão manual) não derrubam."""
import json,re,sys,collections
J=json.load(open(sys.argv[1],encoding='utf-8'))
RK=['E','D','C','B','A','S'];BASE={'E':1,'D':2,'C':4,'B':6,'A':8,'S':12};GRAU={'E':1,'D':1,'C':2,'B':3,'A':4,'S':5}
TIPOS={'Ninjutsu','Genjutsu','Taijutsu','Kenjutsu','Bukijutsu','Marionete','Invocação','Fūinjutsu','Barreira','Ninjutsu médico','Espaço-tempo'}
COND=['atordoado','paralisado','preso','cego','lento','caído','derrubado','em chamas','molhado','empurrado','envenenado','confuso','adormecido','assustado','sangrando','imobilizado','surdo','exausto']
GLOSS=['atordoado','paralisado','preso','cego','lento','caído','derrubado','em chamas','molhado','empurrado','envenenado','surdo']
erro=collections.defaultdict(list);aviso=collections.defaultdict(list)
def E(k,r):erro[k].append(r['nome'])
def A(k,r):aviso[k].append(r['nome'])
ids=collections.Counter(r['id'] for r in J);nomes=collections.Counter(r['nome'].lower() for r in J)
for r in J:
    txt=' '.join(r['regras']).lower()
    if ids[r['id']]>1:E('id duplicado',r)
    if nomes[r['nome'].lower()]>1:E('nome duplicado',r)
    if r['rank'] not in RK:E('rank inválido',r)
    if r['tipo'] not in TIPOS:E('tipo inválido',r)
    if not r['regras']:E('sem regras',r)
    if not isinstance(r['custo'],int) or r['custo']<0:E('custo inválido',r)
    elif r['rank'] in BASE and r['custo']>BASE[r['rank']]*3:A('custo muito acima do rank',r)
    if 'sustent' in (r.get('duracao') or '').lower() or 'enquanto mantiver' in (r.get('duracao') or '').lower():
        m=re.search(r'(\d+) de chakra por rodada',r['duracao'])
        if m and int(m.group(1))<GRAU.get(r['rank'],1):E('manutenção abaixo do Grau',r)
    if re.search(r'clone',r['nome'].lower()+txt) and 'bunshin' in r['nome'].lower() and 'clone das sombras' not in txt and 'chakra dividido' not in txt:A('clone sem a regra global',r)
    for c in re.findall('|'.join(COND),txt):
        if c not in GLOSS:A('condição fora do glossário: '+c,r)
    if len({c for c in ('atordoado','paralisado','preso') if c in txt})>1:A('2+ controles fortes na mesma ficha',r)
    if r['custo'] and r['custo']<BASE.get(r['rank'],0)//2 and r['rank'] in('A','S'):A('custo muito baixo p/ o rank',r)
    if r['rank']=='E' and re.search(r'\dd\d|de dano|envenen',txt) and 'exceção canônica' not in txt:A('rank E com dano sem exceção marcada',r)
    if re.search(r'(clone|bunshin)',r['nome'].lower()) and 'tinta' not in r['nome'].lower() and 'clone das sombras' not in txt and 'só o usuário sobe chakra' in txt and r['rank']=='E':A('clone E com regra de chakra inútil',r)
    if '**' in json.dumps(r,ensure_ascii=False):E('markdown literal (**)',r)
for k,v in sorted(erro.items()):print('ERRO ',k,len(v),v[:6])
for k,v in sorted(aviso.items()):print('aviso',k,len(v),v[:4])
print(f'{len(J)} fichas, {sum(map(len,erro.values()))} erros, {sum(map(len,aviso.values()))} avisos')
sys.exit(1 if erro else 0)
