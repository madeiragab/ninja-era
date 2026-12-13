"""Simulador tático: posição, ataque em área e controle. Complementa o simulador.py.

Uso: python regras/simulador_tatico.py [lutas] > regras/simulacao-tatica-resultados.md

Modelo: campo em linha com 5 posições; a distância entre dois é a diferença, até 2
(corpo a corpo, perto, longe). Um Movimento muda uma posição; o Impulso (1 de chakra)
dá mais uma. Área: -1 dado, uma rolagem contra cada alvo da posição, e só é usada
sem aliado no meio. Kawarimi como Reação. Controle: condições do Livro II, com a proteção contra controle forte.
Fora do modelo: selamento, invocações, clones, cura, terreno e elementos.
"""
import random, sys
import simulador as S
from simulador import DADOS, RANK, ESFORCO, bonus, rola

FIM = 4  # última posição do campo
RESIST = {1: 8, 2: 10, 3: 12, 4: 14, 5: 16}  # resistência do jutsu do rank natural
ALCANCE = {'taijutsu': 0, 'kenjutsu': 0, 'bukijutsu': 1, 'ninjutsu': 2, 'genjutsu': 1}
MARCIAIS = ('taijutsu', 'kenjutsu', 'bukijutsu')
# o controlador também treina Bukijutsu, um passo abaixo do Genjutsu
S.ESTILOS['genjutsu'] = (['E', 'A', 'V', 'I', 'F'], 'E')


def d(x, desv=False, vant=False):
    """Um d(x) com vantagem/desvantagem (as duas se anulam)."""
    a = random.randint(1, x)
    if desv == vant:
        return a
    b = random.randint(1, x)
    return max(a, b) if vant else min(a, b)


class Peca:
    def __init__(s, base, modo, acoes, lado, pos, cfg):
        base.comeca(modo)
        s.x, s.acoes, s.lado, s.pos, s.cfg = base, acoes, lado, pos, cfg
        s.cond = {}  # nome -> turnos restantes (preso: até escapar)
        s.protegido = 0
        s.kaw = 0
        s.turnos_ag = s.sem_dano = s.seguidos = s.pior = 0

    def __getattr__(s, k):
        return getattr(s.x, k)

    def vivo(s):
        return s.x.hp > 0

    def alcance(s):
        return ALCANCE[s.estilo]


def dist(a, b):
    return min(2, abs(a.pos - b.pos))


def vontade(x):
    return 4 + bonus(x.passo('E'))


def mover(p, alvo, afastar):
    passo = 1 if alvo.pos > p.pos else -1
    if afastar:
        passo = -passo
        if alvo.pos == p.pos:
            passo = 1 if p.lado == 1 else -1
    novo = max(0, min(FIM, p.pos + passo))
    andou = novo != p.pos
    p.pos = novo
    return andou


def posiciona(p, inimigos):
    """Gasta o Movimento (e o Impulso) para chegar ao alcance ou fugir de quem encosta."""
    cfg = p.cfg
    alvo = min(inimigos, key=lambda e: (abs(e.pos - p.pos), e.x.hp, random.random()))
    if not cfg['posicao']:
        p.pos = alvo.pos
        return
    livre = 'preso' not in p.cond
    mov = 1 if livre else 0
    if 'caido' in p.cond:  # levantar custa o Movimento
        del p.cond['caido']
        mov = 0
    if 'lento' in p.cond and mov:
        p.meio = not getattr(p, 'meio', False)
        mov = 0 if p.meio else 1
    impulso = 1 if livre and p.x.ch >= 1 else 0
    if p.alcance() == 0:
        if mov and dist(p, alvo) > 0:
            mover(p, alvo, False)
        if impulso and dist(p, alvo) > 0:
            p.x.ch -= 1
            mover(p, alvo, False)
    else:
        if dist(p, alvo) > p.alcance() and mov:
            mover(p, alvo, False)
        elif mov and dist(p, alvo) == 0:
            mover(p, alvo, True)


def controle_forte(alvo, nome, turnos):
    alvo.cond[nome] = turnos
    alvo.protegido = turnos + 1


def defende(alvo, jogada, atacante_estilo, area):
    """Reação. Devolve (errou, aparar)."""
    x = alvo.x
    if not x.react or 'paralisado' in alvo.cond:
        return False, 0
    x.react = False
    # Kawarimi (jutsu de Academia): 2 de chakra; o 1º uso da luta não pede teste
    if x.ch >= 2 and alvo.kaw < 2 and jogada >= x.reflexos() + 3:
        x.ch -= 2
        alvo.kaw += 1
        if alvo.kaw == 1 or d(6) + bonus(x.passo('E')) >= 8 + 3 * (alvo.kaw - 1):
            return True, 0
        return False, 0
    lados = DADOS[min(x.atl, 4)]
    media = (lados + 1) / 2 + bonus(x.passo('A'))
    jutsu = atacante_estilo == 'ninjutsu'
    pode_aparar = x.estilo in MARCIAIS and not jutsu and not area
    if media >= jogada or not pode_aparar:
        r = d(lados, desv=jutsu) + bonus(x.passo('A'))
        if r >= jogada:
            S.ganha_impeto(x)
            return True, 0
        return False, 0
    return False, x.bonus_ataque()


def golpe(p, alvos, time, inimigos, tecnica, dados, area=False, vant_impeto=False, extra=False):
    x = p.x
    estilo = x.estilo if x.estilo != 'genjutsu' else 'bukijutsu'  # o controlador joga kunai
    bonus_at = x.bonus_ataque() if x.estilo != 'genjutsu' else bonus(x.passo('A'))
    lados = x.dado_disc() if x.estilo != 'genjutsu' else DADOS[max(0, min(x.disc, 4) - 1)]
    base = random.random()  # a mesma rolagem contra todos os alvos da área
    for alvo in alvos:
        ally_colado = any(a is not p and a.vivo() and a.pos == alvo.pos for a in time)
        vant = vant_impeto or 'caido' in alvo.cond or 'preso' in alvo.cond or (p.pos == alvo.pos and ally_colado)
        desv = 'caido' in p.cond or 'cego' in p.cond
        if area:
            jog = int(base * lados) + 1
        else:
            jog = d(lados, desv=desv, vant=vant)
        jog += bonus_at + x.extra_disc()
        defesa = alvo.x.reflexos()
        if jog < defesa:
            continue
        errou, aparar = defende(alvo, jog, estilo, area)
        if errou:
            continue
        if tecnica:
            dano, dado = rola(dados, 6) + bonus_at, 6
        else:
            dado = x.dado_disc() if x.estilo == 'taijutsu' else {'kenjutsu': 8, 'bukijutsu': 6, 'genjutsu': 6, 'ninjutsu': 4}[x.estilo]
            dano = rola(1, dado) + bonus_at
        m = x.modo or {}
        if extra:
            dano += max(rola(1, 6), rola(*m['dano']) if 'dano' in m else 0)
        elif 'dano' in m:
            dano += rola(*m['dano'])
        cheio = rola(1, dado) if jog - defesa >= 5 else 0
        if aparar:
            dano = max(0, dano - aparar)
            S.ganha_impeto(alvo.x)
        alvo.x.hp -= S.dano_recebido(alvo.x, dano, cheio)
        if x.estilo in MARCIAIS and not tecnica:
            S.ganha_impeto(x)


def controla(p, inimigos):
    """Genjutsu: paralisia (rank A) ou atordoar (rank D). Devolve True se usou a ação."""
    x = p.x
    livres = [e for e in inimigos if 'atordoado' not in e.cond and 'paralisado' not in e.cond and dist(p, e) <= 2
              and not (e.protegido and p.cfg['protecao'])]
    if not livres:
        return False
    alvo = max(livres, key=lambda e: (e.acoes, e.x.hp))
    nome, custo, turnos = ('paralisado', 8, 1) if x.g >= 4 and x.ch >= 8 else ('atordoado', 2, 1)
    if x.ch < custo:
        return False
    x.ch -= custo
    jog = d(x.dado_disc()) + x.bonus_ataque() + x.extra_disc()
    if jog >= vontade(alvo.x):
        controle_forte(alvo, nome, turnos)
    return True


def ataque(p, time, inimigos):
    x = p.x
    vivos = [e for e in inimigos if e.vivo()]
    if not vivos:
        return
    if x.estilo == 'genjutsu' and p.cfg['controle'] and controla(p, vivos):
        return  # controla só quem não está protegido; senão, ataca
        return
    alcance = p.alcance()
    perto = [e for e in vivos if dist(p, e) <= alcance]
    if not perto:
        # Ímpeto: +1 faixa antes do ataque
        if x.estilo in MARCIAIS and x.impeto >= 1:
            perto = [e for e in vivos if dist(p, e) <= alcance + 1]
            if perto:
                x.impeto -= 1
                p.pos = min(perto, key=lambda e: (e.x.hp, random.random())).pos
        if not perto:
            return
    alvo = min(perto, key=lambda e: (e.x.hp, random.random()))
    vant, extra = False, False
    marcial = x.estilo in MARCIAIS
    if marcial:
        if x.impeto >= 2:
            x.impeto -= 2
            vant = True
        elif x.impeto >= 1:
            x.impeto -= 1
            if p.cfg['controle'] and len(time) > 1 and 'caido' not in alvo.cond:
                if random.randint(1, DADOS[min(alvo.x.atl, 4)]) + bonus(alvo.x.passo('A')) < 8:
                    alvo.cond['caido'] = 1
            else:
                extra = True
    tecnica, dados = False, 0
    custo, nd = RANK[x.g]
    if x.tec and (marcial or x.estilo == 'genjutsu'):
        if x.g == 1:
            tecnica, dados = True, 1
        else:
            preco = 0 if x.gratis else ESFORCO[x.g]
            if x.hp > preco + x.hpmax * 0.35:
                tecnica, dados = True, nd
                if x.gratis:
                    x.gratis -= 1
                else:
                    x.hp -= preco
    elif x.tec and x.estilo == 'ninjutsu':
        for g in range(x.g, 0, -1):
            c, n = RANK[g]
            if x.ch >= c:
                x.ch -= c
                tecnica, dados = True, n
                break
    if tecnica and p.cfg['area'] and x.estilo in ('ninjutsu', 'bukijutsu') and x.g >= 2 and dados >= 2:
        grupos = {}
        for e in perto:
            grupos.setdefault(e.pos, []).append(e)
        limpos = [v for pos, v in grupos.items()
                  if len(v) >= 2 and not any(a.vivo() and a.pos == pos for a in time)]
        if limpos:
            golpe(p, max(limpos, key=len), time, inimigos, True, dados - 1, area=True)
            return
    golpe(p, [alvo], time, inimigos, tecnica, dados, vant_impeto=vant, extra=extra)


STATS = {}  # estilo -> [turnos, sem dano, lutas-personagem, com 3+ turnos secos seguidos]
PROTAGONISTA = [0]  # quedas do primeiro personagem do time 1


def registra(p, causou):
    p.turnos_ag += 1
    p.sem_dano += not causou
    p.seguidos = 0 if causou else p.seguidos + 1
    p.pior = max(p.pior, p.seguidos)


def fecha(a, pecas):
    PROTAGONISTA[0] += not a[0].vivo()
    for p in pecas:
        s = STATS.setdefault(p.estilo, [0, 0, 0, 0])
        s[0] += p.turnos_ag
        s[1] += p.sem_dano
        s[2] += 1
        s[3] += p.pior >= 3


def turno(p, time, inimigos):
    x = p.x
    x.react = True
    x.ch = S.recupera(x)
    m = x.modo
    if m:
        x.turnos += 1
        if x.turnos > m.get('max', 99):
            x.hp -= int(x.hpmax * m.get('refluxo', 0))
            x.modo = m = None
    if m:
        if m.get('byakugo'):
            if x.selo >= 2:
                x.selo -= 2
                x.hp = min(x.hpmax, x.hp + 5)
            else:
                x.modo = m = None
        elif m.get('regen'):
            x.hp = min(x.hpmax, x.hp + m['regen'])
    m = S.drena(x)
    if x.hp <= 0:
        return
    vivos = [e for e in inimigos if e.vivo()]
    if 'paralisado' not in p.cond and vivos:
        posiciona(p, vivos)
        if 'atordoado' not in p.cond:
            antes = sum(e.x.hp for e in inimigos)
            for _ in range(p.acoes):
                ataque(p, time, inimigos)
            registra(p, sum(e.x.hp for e in inimigos) < antes)
        else:
            registra(p, False)
    elif vivos:
        registra(p, False)
    for c in ('atordoado', 'paralisado', 'cego', 'lento'):
        if c in p.cond:
            p.cond[c] -= 1
            if p.cond[c] <= 0:
                del p.cond[c]
    if 'preso' in p.cond:
        if random.randint(1, DADOS[min(x.atl, 4)]) + bonus(x.passo('F')) >= RESIST[x.g]:
            del p.cond['preso']
    p.protegido = max(0, p.protegido - 1)
    if m and m.get('perde'):
        x.hp -= -int(-x.hpmax * m['perde'] // 1)


CFG = {'posicao': True, 'area': True, 'controle': True, 'protecao': True, 'inicio': 2}


def luta(t1, t2, cfg, limite=40):
    meio = FIM // 2
    ini = 0 if not cfg['posicao'] else cfg['inicio']
    a = [Peca(x, m, n, 1, meio - (ini + 1) // 2, cfg) for x, m, n in t1]
    b = [Peca(x, m, n, 2, meio + ini // 2, cfg) for x, m, n in t2]
    ordem = a + b
    random.shuffle(ordem)
    ordem.sort(key=lambda p: -random.randint(1, DADOS[min(p.x.passo('A'), 4)]))
    for r in range(1, limite + 1):
        for p in ordem:
            if p.vivo():
                turno(p, a if p.lado == 1 else b, b if p.lado == 1 else a)
            v1, v2 = any(y.vivo() for y in a), any(y.vivo() for y in b)
            if not (v1 and v2):
                fecha(a, a)
                return (1 if v1 else 2 if v2 else 0), r, sum(not y.vivo() for y in a)
    fecha(a, a)
    return 0, limite, sum(not y.vivo() for y in a)


def taxa(mk1, mk2, n, **kw):
    """(vitória do time 1, rodadas, caídos do time 1, empates por limite)."""
    cfg = {**CFG, **kw}
    v = rod = caidos = emp = 0
    for _ in range(n):
        w, r, c = luta(mk1(), mk2(), cfg)
        v += w == 1
        emp += w == 0
        rod += r
        caidos += c
    return v / n, rod / n, caidos / n, emp / n


def time_(estilos, nivel):
    return lambda: [(S.Lutador(e, nivel), None, 1) for e in estilos]


def pct(v):
    return f'{v * 100:.0f}%'


def autoteste():
    random.seed(1)
    assert 0.4 < taxa(S.um('taijutsu', 9), S.um('taijutsu', 9), 800)[0] < 0.6  # espelho
    assert taxa(S.um('ninjutsu', 9), S.um('ninjutsu', 1), 200)[0] > 0.9
    assert taxa(S.um('genjutsu', 9), S.um('genjutsu', 9), 200)[3] < 0.2  # controle não pode travar a luta
    a, b = S.Lutador('taijutsu', 5), S.Lutador('ninjutsu', 5)
    a.comeca(), b.comeca()
    p, q = Peca(a, None, 1, 1, 0, CFG), Peca(b, None, 1, 2, 4, CFG)
    assert dist(p, q) == 2
    posiciona(p, [q])
    assert p.pos == 2  # Movimento + Impulso


ESTILOS = ['taijutsu', 'kenjutsu', 'bukijutsu', 'ninjutsu', 'genjutsu']
PADRAO = ['taijutsu', 'kenjutsu', 'bukijutsu', 'ninjutsu']
NIVEIS = S.NIVEIS


def tabela(titulo, linhas, colunas, cel):
    print(f'### {titulo}\n')
    print('| | ' + ' | '.join(colunas) + ' |')
    print('|---' * (len(colunas) + 1) + '|')
    for nome, arg in linhas:
        print(f'| {nome} | ' + ' | '.join(cel(arg, i) for i in range(len(colunas))) + ' |')
    print()


def main(n):
    autoteste()
    random.seed(11)
    cols = [f'Nv {x}' for x in NIVEIS]
    print('# Resultados do simulador tático\n')
    print(f'Gerado por `python regras/simulador_tatico.py {n}`. Posição, área e controle ligados. '
          f'{n} lutas por célula. Selamento, invocações, clones, cura, terreno e elementos ficam de fora.\n')

    print('## 1. Duelos (vitória da linha, média dos seis níveis)\n')
    for titulo, ini in (('Começando perto', 1), ('Começando longe', 2)):
        cel = {}
        for a in ESTILOS:
            for i, b in enumerate(ESTILOS):
                cel[a, i] = sum(taxa(S.um(a, x), S.um(b, x), n // 4, inicio=ini)[0] for x in NIVEIS) / 6
        tabela(titulo, [(a, a) for a in ESTILOS], ESTILOS, lambda a, i: pct(cel[a, i]))

    print('## 2. O que cada regra muda (grupo padrão de 4)\n')
    for nome, cats in (('8 Soldados', ['Soldado'] * 8), ('6 Comuns', ['Comum'] * 6), ('1 Chefe', ['Chefe'])):
        tabela(f'Contra {nome}: vitória / caídos',
               [('nada', dict(posicao=False, area=False, controle=False)), ('só posição', dict(area=False, controle=False)),
                ('+ área', dict(controle=False)), ('+ controle', {})], cols,
               lambda kw, i: (lambda r: f'{pct(r[0])} / {r[2]:.1f}')(taxa(time_(PADRAO, NIVEIS[i]), S.bando(NIVEIS[i], cats), n, **kw)))

    print('## 3. Quantos controladores no grupo\n')
    comp = [('nenhum', PADRAO), ('1', ['taijutsu', 'kenjutsu', 'ninjutsu', 'genjutsu']),
            ('2', ['taijutsu', 'kenjutsu', 'genjutsu', 'genjutsu']), ('4', ['genjutsu'] * 4)]
    for nome, cats in (('1 Chefe', ['Chefe']), ('3 Elites', ['Elite'] * 3)):
        tabela(f'Contra {nome}', comp, cols,
               lambda e, i: pct(taxa(time_(e, NIVEIS[i]), S.bando(NIVEIS[i], cats), n)[0]))
    tabela('1 Chefe, com 2 controladores, sem a proteção contra controle forte',
           [('com proteção', True), ('sem proteção', False)], cols,
           lambda pr, i: pct(taxa(time_(comp[2][1], NIVEIS[i]), S.bando(NIVEIS[i], ['Chefe']), n, protecao=pr)[0]))

    print('## 4. Encontros do Livro IV (grupo padrão)\n')
    tabela('Vitória / caídos', list(S.ENCONTROS.items()), cols,
           lambda c, i: (lambda r: f'{pct(r[0])} / {r[2]:.1f}')(taxa(
               time_(PADRAO, NIVEIS[i]), S.bando(NIVEIS[i], c[:5] if i == 0 and c == ['Soldado'] * 8 else c), n)))

    print('## 5. Modos contra uma dupla (taijutsu + ninjutsu)\n')
    tabela('Vitória do usuário', [(k, v) for k, v in S.MODOS.items()], ['Vitória'],
           lambda v, i: pct(taxa(S.um('taijutsu', v[0], v[1]), time_(['taijutsu', 'ninjutsu'], v[0]), n)[0]))


def solo(n):
    print('## 6. Campanha solo: protagonista (taijutsu) com NPCs de party completos\n')
    print('Vitória do grupo / protagonista caído, média dos seis níveis. Inimigos: Comuns (e um Soldado nas metades).\n')

    def comp(pa):
        return ['Comum'] * int(pa) + (['Soldado'] if pa % 1 >= .5 else [])

    def cel(k, i):
        v = quedas = 0
        for niv in NIVEIS:
            PROTAGONISTA[0] = 0
            v += taxa(time_(PADRAO[:k], niv), S.bando(niv, comp(k * (1, 1.25, 1.5)[i])), n)[0]
            quedas += PROTAGONISTA[0] / n
        return f'{pct(v / 6)} / {pct(quedas / 6)}'
    tabela('Vitória / protagonista caído', [(f'{k - 1} NPC' if k > 1 else 'sozinho', k) for k in (1, 2, 3, 4)],
           ['Normal', 'Difícil', 'Extrema'], cel)


def erros(n):
    STATS.clear()
    random.seed(5)
    for niv in NIVEIS:
        taxa(time_(PADRAO, niv), S.bando(niv, ['Comum'] * 4), n)
        taxa(time_(['genjutsu'] * 2, niv), S.bando(niv, ['Comum'] * 2), n)
    print('## 7. Erros e turnos sem dano\n')
    print('Turno sem dano: errou, o alvo esquivou, aparou tudo ou se substituiu, estava atordoado, fora de alcance ou usou controle.\n')
    print('| Estilo | Turnos sem dano | Lutas com 3 ou mais turnos secos seguidos |\n|---|---|---|')
    for e in ESTILOS:
        t, s, l, q = STATS[e]
        print(f'| {e} | {pct(s / t)} | {pct(q / l)} |')
    print()


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    main(N)
    solo(N)
    erros(N)
