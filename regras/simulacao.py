import random,statistics,sys,itertools
D=[4,6,8,10,12]
def grau(l): return 1+(l-1)//4
def teto(g): return {1:8,2:10}.get(g,12)
bon=lambda d:d//2
RANK={1:(2,1),2:(4,2),3:(6,3),4:(8,4),5:(12,6)}  # custo, dados d6 do rank natural (Grau)
def build(order,l):
    g=grau(l); cap=teto(g)
    att={k:4 for k in ['F','A','V','I','E']}
    steps=5+l//4
    i=0
    while steps>0:
        k=order[i%len(order)]
        if att[k]<min(cap,8 if l==1 else cap):
            att[k]=D[D.index(att[k])+1]; steps-=1
        i+=1
        if i>200: break
    disc=4; ath=4
    ds=8+(l-1)
    while ds>0:
        if disc<cap: disc=D[D.index(disc)+1];ds-=1
        elif ath<cap: ath=D[D.index(ath)+1];ds-=1
        else: break
    return att,disc,ath
BUILDS={'ninja':(['E','A','V','I','F'],'E'),'bruto':(['V','F','A','E','I'],'F'),'veloz':(['A','E','V','I','F'],'A')}
def vida(att,l,f):
    V=att['V'];bv=bon(V)
    if f=='atual': return 10+V+(l-1)*bv
    if f=='metade': return 10+V+(l-1)*((bv+1)//2)
def fighter(name,l,f):
    order,main=BUILDS[name]; att,disc,ath=build(order,l)
    g=grau(l)
    ch=D[min(D.index(att['V']),D.index(att['E']))] if False else (att['V']+att['E'])//2
    # chakra die = média dos passos
    iv=(D.index(att['V'])+D.index(att['E']))//2
    pool=D[iv]
    return dict(hp=vida(att,l,f),pool=pool,disc=disc,ath=ath,bm=bon(att[main]),ba=bon(att['A']),g=g,defn=4+bon(att['A']))
def roll(n,s): return sum(random.randint(1,s) for _ in range(n))
def attack(a,b,ch):
    g=a['g']
    cost,nd=RANK[g]
    use=None
    if ch>=cost: use=(cost,nd)
    elif g>1 and ch>=RANK[g-1][0]: use=RANK[g-1]
    if use: dano=lambda crit:roll(use[1]+crit,6)+a['bm']; c=use[0]
    else: dano=lambda crit:random.randint(1,a['disc'])+a['bm']; c=0
    r=random.randint(1,a['disc'])+a['bm']
    if r<b['defn']: return c,0
    # esquiva
    if b['react']:
        b['react']=False
        e=random.randint(1,b['ath'])+b['ba']
        if e>=r: return c,0
    return c,dano(1 if r-b['defn']>=5 else 0)
def duel(A,B):
    A=dict(A);B=dict(B);A['ch']=A['pool'];B['ch']=B['pool']
    ini=random.randint(1,12)+0
    order=[A,B] if random.random()<.5 else [B,A]
    for rd in range(1,40):
        for x in order: x['react']=True
        for me in order:
            you=B if me is A else A
            me['ch']=min(me['pool'],me['ch']+me['g'])
            c,dm=attack(me,you,me['ch']); me['ch']-=c; you['hp']-=dm
            if you['hp']<=0: return rd,me is A
    return 40,None
def run(l,f,n=4000):
    out={}
    for a,b in itertools.combinations_with_replacement(BUILDS,2):
        rs=[];wa=0
        for _ in range(n):
            r,w=duel(fighter(a,l,f),fighter(b,l,f)); rs.append(r); wa+=bool(w)
        out[(a,b)]=(statistics.median(rs),wa/n)
    return out
if __name__=='__main__':
    for f in ('atual','metade'):
        print('==',f)
        for l in (1,5,9,13,17,20):
            o=run(l,f,1500)
            med=statistics.mean(v[0] for v in o.values())
            f0=fighter('ninja',l,f)
            print(f'nível {l:2d} Grau {grau(l)} duração média {med:4.1f} rodadas | vida ninja {f0["hp"]} chakra {f0["pool"]} | '+' '.join(f'{a[:2]}x{b[:2]}:{v[1]*100:.0f}%' for (a,b),v in o.items() if a!=b))
