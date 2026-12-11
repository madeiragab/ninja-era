# Gera as tabelas de criação rápida do Livro IV (conjuntos de atributos e modelos de treino) e confere os orçamentos.
import sys
D=['d4','d6','d8','d10','d12'];CAPG={1:2,2:3,3:4,4:4,5:4}
def budget(n): return 5+(n>=4)+(n>=8)+(n>=12)+(n>=16)+(n>=20)
def tre(n): return 8+n-1
FAIXAS=[('1 a 3',1,1),('4',4,1),('5 a 7',5,2),('8',8,2),('9 a 11',9,3),('12',12,3),('13 a 15',13,4),('16',16,4),('17 a 19',17,5),('20',20,5)]
ARQ={'Lutador de força':['Fo','Vi','Ag','Es','In'],'Lutador veloz':['Ag','Fo','Vi','Es','In'],'Resistente':['Vi','Fo','Es','Ag','In'],
'Usuário de Ninjutsu':['Es','Vi','Ag','Fo','In'],'Usuário de Genjutsu':['Es','In','Vi','Ag','Fo'],'Médico ou sensor':['In','Es','Vi','Ag','Fo']}
def conjunto(o,b,cap):
    s={a:0 for a in o};r=b
    while r:
        p=False
        for i in [0,0,1,1,2,2,3,0,1,2,3,4]:
            if r and s[o[i]]<cap: s[o[i]]+=1;r-=1;p=True
        assert p
    return s
def attr_table():
    rows=['| Arquétipo | Níveis | Fo | Ag | Vi | Es | In | Passos |','|---|---|---|---|---|---|---|---|']
    for arq,o in ARQ.items():
        for lab,n,g in FAIXAS:
            b=budget(n);s=conjunto(o,b,CAPG[g]);assert sum(s.values())==b and max(s.values())<=CAPG[g]
            rows.append(f"| {arq} | {lab} | "+' | '.join(D[s[a]] for a in ['Fo','Ag','Vi','Es','In'])+f" | {b} |")
    return '\n'.join(rows)
MOD={'Marcial (Taijutsu)':['Taijutsu','Taijutsu','Atletismo','Taijutsu','Atletismo','Furtividade','Taijutsu','Atletismo'],
'Espadachim (Kenjutsu)':['Kenjutsu','Kenjutsu','Atletismo','Kenjutsu','Atletismo','Furtividade','Kenjutsu','Atletismo'],
'Ferramentas (Bukijutsu)':['Bukijutsu','Bukijutsu','Furtividade','Bukijutsu','Atletismo','Furtividade','Bukijutsu','Atletismo'],
'Ninjutsu':['Ninjutsu','Controle de Chakra','Ninjutsu','Controle de Chakra','Ninjutsu','Atletismo','Controle de Chakra','Ninjutsu'],
'Genjutsu':['Genjutsu','Controle de Chakra','Genjutsu','Controle de Chakra','Genjutsu','Investigação','Controle de Chakra','Genjutsu'],
'Médico':['Medicina','Ninjutsu','Controle de Chakra','Medicina','Ninjutsu','Controle de Chakra','Medicina','Investigação'],
'Sensor':['Investigação','Ninjutsu','Controle de Chakra','Investigação','Ninjutsu','Controle de Chakra','Investigação','Ninjutsu'],
'Infiltrador':['Furtividade','Bukijutsu','Furtividade','Enganação','Bukijutsu','Furtividade','Atletismo','Enganação'],
'Generalista':['Ninjutsu','Taijutsu','Bukijutsu','Atletismo','Controle de Chakra','Investigação','Furtividade','Ninjutsu']}
def treino(o,b,cap):
    # a 1ª da lista vai até o teto; a 2ª até 1 passo abaixo; as demais até 2 passos abaixo
    fis=o[0] in ('Taijutsu','Kenjutsu','Bukijutsu','Furtividade')   # especialista físico não precisa de chakra
    o=o+['Atletismo','Investigação','Conhecimento Ninja','Furtividade']+([] if fis else ['Controle de Chakra','Medicina'])+['Enganação','Influência']
    ordem=[];[ordem.append(k) for k in o if k not in ordem]
    lim={k:max(cap-(0 if i<2 else 1 if i<4 else 2),0) for i,k in enumerate(ordem)}
    v={};i=0
    while b>0 and any(v.get(k,0)<lim[k] for k in ordem):
        k=o[i%len(o)];i+=1
        if v.get(k,0)<lim[k]: v[k]=v.get(k,0)+1;b-=1
    return v,b
def train_table():
    T=['| Modelo | Níveis 1 a 3 (8 passos) | Nível 5 (12) | Nível 9 (16) | Nível 13 (20) | Nível 17 (24) |','|---|---|---|---|---|---|']
    for m,o in MOD.items():
        cs=[]
        for n,g in ((1,1),(5,2),(9,3),(13,4),(17,5)):
            v,sob=treino(o,tre(n),CAPG[g]);assert sum(v.values())+sob==tre(n)
            s=', '.join(f"{k} {D[x]}" for k,x in sorted(v.items(),key=lambda kv:-kv[1]) if x>0)
            cs.append(s+(f"; sobram {sob}" if sob else ''))
        T.append(f"| {m} | "+' | '.join(cs)+' |')
    return '\n'.join(T)
if __name__=='__main__':
    open('regras/inimigos/_attr.md','w',encoding='utf-8').write(attr_table());open('regras/inimigos/_treino.md','w',encoding='utf-8').write(train_table());print('ok')
