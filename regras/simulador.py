"""Simulador de combate do Ninja Era (Monte Carlo).

Uso: python regras/simulador.py [lutas por cenário] > regras/simulacao-resultados.md

Simplificações: sem posicionamento, sem controle/condições além do tiro de Ímpeto,
jutsu representado pelo dano típico do rank no catálogo, IA sempre ataca.
Serve para comparar construções entre si, não para prever uma sessão.
"""
import math, random, sys

DADOS = [4, 6, 8, 10, 12]
NIVEIS = [1, 5, 9, 13, 17, 20]
GRAU = lambda n: 1 + (n - 1) // 4
RANK = {1: (2, 1), 2: (4, 2), 3: (6, 3), 4: (8, 4), 5: (12, 6)}  # grau: (chakra, d6)
ESFORCO = {1: 0, 2: 2, 3: 3, 4: 4, 5: 5}

ESTILOS = {  # ordem de atributos, atributo do ataque
    'taijutsu': (['A', 'V', 'F', 'E', 'I'], 'A'),
    'kenjutsu': (['F', 'V', 'A', 'E', 'I'], 'F'),
    'bukijutsu': (['A', 'V', 'E', 'F', 'I'], 'A'),
    'ninjutsu': (['E', 'V', 'A', 'I', 'F'], 'C'),
}


def bonus(passo):
    """Passo 0..4 = d4..d12; cada passo além do d12 dá +1 no bônus (máx. +8)."""
    return min(DADOS[min(passo, 4)] // 2 + max(0, passo - 4), 8)


def rola(n, lados):
    return sum(random.randint(1, lados) for _ in range(n))


class Lutador:
    def __init__(s, estilo, nivel, vig=None):
        s.estilo, s.nivel, s.g = estilo, nivel, GRAU(nivel)
        ordem, s.chave = ESTILOS[estilo]
        teto = {1: 2, 2: 3}.get(s.g, 4)
        s.att = dict.fromkeys('FAVIE', 0)
        passos, i = 5 + nivel // 4, 0
        while passos and i < 200:
            k = ordem[i % 3]  # dois atributos principais e um de apoio
            if s.att[k] < teto:
                s.att[k] += 1
                passos -= 1
            i += 1
            if i == 60:
                ordem = ordem[1:] + ordem[:1]
        if vig is not None:
            s.att['V'] = vig
        s.disc = min(teto, 2 + (nivel - 1) // 3)
        s.atl = min(teto, 1 + (nivel - 1) // 4)
        v = DADOS[s.att['V']]
        s.hpmax = 10 + v + math.ceil((nivel - 1) * (v // 2) / 2)
        s.pool = DADOS[(s.att['V'] + s.att['E']) // 2]
        s.modo = None
        s.tec, s.menos = True, 0  # inimigos simplificados

    # --- valores derivados (com modo ligado)
    def passo(s, k):
        return s.att[k] + (s.modo.get('att', {}).get(k, 0) if s.modo else 0)

    def passo_disc(s):
        return max(0, s.disc - s.menos + (s.modo.get('disc', 0) if s.modo else 0))

    def bonus_ataque(s):
        if s.chave == 'C':
            return bonus((s.att['V'] + s.att['E']) // 2)
        return bonus(s.passo(s.chave))

    def dado_disc(s):
        return DADOS[min(s.passo_disc(), 4)]

    def extra_disc(s):
        return max(0, s.passo_disc() - 4)

    def reflexos(s):
        return 4 + bonus(s.passo('A'))

    def comeca(s, modo=None):
        s.hp, s.ch, s.react, s.impeto, s.gratis = s.hpmax, s.pool, True, 0, 1
        s.modo, s.turnos, s.selo, s.ferido = modo, 0, 32, False
        s.teto = s.pool
        if modo and 'dreno' in modo:  # Jinchūriki: +1 de chakra por cauda (usa a Kokuō, 5)
            s.teto = s.ch = s.pool + 5


def dano_recebido(alvo, d, cheio_extra):
    """Ordem do dano: reduções fixas depois dos dados; o dado de cheio ignora."""
    if alvo.modo:
        d = max(1, d - alvo.modo.get('rd', 0))
    return d + cheio_extra


def ataca(a, b):
    if a.hp <= 0:
        return
    marcial = a.estilo != 'ninjutsu'
    custo, nd = RANK[a.g]
    tecnica, dados = False, 0
    if not a.tec:
        pass
    elif marcial:
        if a.g == 1:
            tecnica, dados = True, 1
        else:
            preco = 0 if a.gratis else ESFORCO[a.g]
            if a.hp > preco + a.hpmax * 0.35:
                tecnica, dados = True, nd
                if a.gratis:
                    a.gratis -= 1
                else:
                    a.hp -= preco
    else:
        for g in range(a.g, 0, -1):
            c, n = RANK[g]
            if a.ch >= c + 4 * (a.modo or {}).get('dreno', 0):  # guarda chakra para a troca
                a.ch -= c
                tecnica, dados = True, n
                break
    vant, extra = False, 0
    if marcial:
        if a.impeto >= 2:
            a.impeto -= 2
            vant = True
        elif a.impeto >= 1:
            a.impeto -= 1
            extra = 1
    d20 = random.randint(1, a.dado_disc())
    if vant:
        d20 = max(d20, random.randint(1, a.dado_disc()))
    jogada = d20 + a.bonus_ataque() + a.extra_disc()
    if jogada < b.reflexos():
        return
    if b.react:
        b.react = False
        esq = random.randint(1, DADOS[min(b.atl, 4)])
        if a.estilo == 'ninjutsu':  # desvantagem contra jutsu
            esq = min(esq, random.randint(1, DADOS[min(b.atl, 4)]))
        esq += bonus(b.passo('A'))
        media_esq = (DADOS[min(b.atl, 4)] + 1) / 2 + bonus(b.passo('A'))
        if media_esq >= jogada or b.estilo == 'ninjutsu' or a.estilo == 'ninjutsu':
            if esq >= jogada:
                ganha_impeto(b)
                return
            aparar = 0
        else:
            aparar = b.bonus_ataque()
    else:
        aparar = 0
    if a.estilo == 'ninjutsu':
        aparar = 0
    if tecnica:
        d = rola(dados, 6) + a.bonus_ataque()
        dado = 6
    else:
        dado = a.dado_disc() if a.estilo == 'taijutsu' else {'kenjutsu': 8, 'bukijutsu': 6, 'ninjutsu': 4}[a.estilo]
        d = rola(1, dado) + a.bonus_ataque()
    m = a.modo or {}
    if extra:  # um só acréscimo externo: fica o maior
        d += max(rola(1, 6), rola(*m['dano']) if 'dano' in m else 0)
    elif 'dano' in m:
        d += rola(*m['dano'])
    cheio = rola(1, dado) if jogada - b.reflexos() >= 5 else 0
    if aparar:
        d = max(0, d - aparar)
        ganha_impeto(b)
    d = dano_recebido(b, d, cheio)
    b.hp -= d
    if marcial and not tecnica:
        ganha_impeto(a)


def ganha_impeto(x):
    if x.estilo != 'ninjutsu':
        x.impeto = min(x.g + 2, x.impeto + 1)


def turno(a, inimigos):
    a.react = True
    a.ch = recupera(a)
    m = a.modo
    if m:
        a.turnos += 1
        if a.turnos > m.get('max', 99):
            a.hp -= int(a.hpmax * m.get('refluxo', 0))
            a.modo = m = None
    if m:
        if m.get('byakugo'):
            if a.selo >= 2:
                a.selo -= 2
                a.hp = min(a.hpmax, a.hp + 5)
            else:
                a.modo = m = None
        elif m.get('regen'):
            a.hp = min(a.hpmax, a.hp + m['regen'])
    m = drena(a)
    if a.hp <= 0:
        return
    for _ in range(a.acoes):
        vivos = [x for x in inimigos if x.hp > 0]
        if vivos:
            ataca(a, min(vivos, key=lambda x: x.hp))
    if m and m.get('perde'):
        a.hp -= math.ceil(a.hpmax * m['perde'])


def luta(t1, t2, limite=40):
    """t1/t2: listas de (lutador, modo, ações). Devolve (vencedor 1/2/0, rodadas, caídos t1)."""
    for time in (t1, t2):
        for x, modo, acoes in time:
            x.comeca(modo)
            x.acoes = acoes
    a, b = [x[0] for x in t1], [x[0] for x in t2]
    ordem = [(x, b) for x in a] + [(x, a) for x in b]
    random.shuffle(ordem)
    ordem.sort(key=lambda p: -random.randint(1, DADOS[min(p[0].passo('A'), 4)]))
    for r in range(1, limite + 1):
        for x, inim in ordem:
            if x.hp > 0:
                turno(x, inim)
            v1, v2 = any(y.hp > 0 for y in a), any(y.hp > 0 for y in b)
            if not (v1 and v2):
                return (1 if v1 else 2 if v2 else 0), r, sum(y.hp <= 0 for y in a)
    return 0, limite, sum(y.hp <= 0 for y in a)


def taxa(mk1, mk2, n):
    v = rod = caidos = 0
    for _ in range(n):
        w, r, c = luta(mk1(), mk2(), 40)
        v += w == 1
        rod += r
        caidos += c
    return v / n, rod / n, caidos / n


def um(estilo, nivel, modo=None, **kw):
    return lambda: [(Lutador(estilo, nivel, **kw), modo, 1)]


# ---------------- modos (números dos livros)
def todos(f, a, v):
    return {'F': f, 'A': a, 'V': v}


PORTOES = {  # passos, taijutsu, dado extra, perda, turnos
    1: (todos(1, 1, 0), 0, None, 0, 10), 2: (todos(1, 1, 1), 0, None, 0, 8),
    3: (todos(2, 1, 1), 0, (1, 4), .01, 8), 4: (todos(2, 2, 1), 0, (1, 6), .02, 6),
    5: (todos(2, 2, 2), 1, (1, 8), .03, 5), 6: (todos(2, 2, 2), 2, (1, 10), .05, 4),
    7: (todos(2, 2, 2), 2, (2, 8), .08, 3), 8: (todos(4, 4, 4), 3, (3, 12), .10, 3),
}


def portao(n):
    att, disc, dano, perde, mx = PORTOES[n]
    m = {'att': att, 'disc': disc, 'perde': perde, 'max': mx}
    if dano:
        m['dano'] = dano
    return m


MODOS = {
    'Marca I': (5, {'att': todos(1, 1, 0), 'max': 12}),
    'Marca II': (9, {'att': todos(2, 2, 0), 'max': 4, 'refluxo': .25}),
    'Sábio imperfeito': (9, {'att': todos(2, 2, 1), 'max': 4}),
    'Sábio perfeito': (13, {'att': todos(2, 2, 2), 'max': 6}),
    'Bijū Nível 1': (9, {'att': todos(2, 2, 0), 'rd': 0, 'regen': 2, 'max': 12}),
    'Bijū II Básico': (13, {'att': todos(2, 2, 2), 'rd': 1, 'max': 8}),
    'Bijū II Avançado': (13, {'att': todos(2, 2, 2), 'disc': 1, 'rd': 1, 'max': 7}),
    'Bijū Nível 3': (17, {'att': todos(2, 2, 2), 'disc': 1, 'rd': 2, 'max': 7}),
    'Byakugō': (9, {'byakugo': True, 'dano': (1, 8)}),
}
for p, niv in zip(range(1, 9), [5, 5, 9, 9, 13, 17, 20, 20]):
    MODOS[f'Portão {p}'] = (niv, portao(p))
# Bijū: dominação paga 1/1/2/2 de chakra pessoal por turno; cooperação não paga e ganha um passo
for nome, dreno in (('Bijū Nível 1', 1), ('Bijū II Básico', 1), ('Bijū II Avançado', 2), ('Bijū Nível 3', 2)):
    niv, m = MODOS[nome]
    att = dict(m['att'])
    att[min(att, key=att.get)] += 1
    MODOS[nome + ' (cooperação)'] = (niv, dict(m, att=att, dreno=0))
    MODOS[nome] = (niv, dict(m, dreno=dreno))


# ---------------- encontros (Livro IV)
# (PA, vida, ações, passos a menos, usa técnica de rank) — Livro IV
CATEGORIAS = {'Figurante': (.25, .25, 1, 3, False), 'Soldado': (.5, .5, 1, 3, False),
              'Comum': (1, 1, 1, 2, False), 'Veterano': (1.5, 1.25, 1, 1, False),
              'Elite': (2.5, 1.5, 2, 1, False), 'Chefe': (4, 2, 3, 0, True)}


def npc(nivel, categoria, i):
    _, hp, acoes, menos, tec = CATEGORIAS[categoria]
    x = Lutador(list(ESTILOS)[i % 3], nivel)
    x.hpmax = max(1, int(x.hpmax * hp))
    x.menos, x.tec = menos, tec
    if categoria in ('Figurante', 'Soldado'):
        x.disc, x.menos = 0, 0  # atacam sempre com d4
    return x, None, acoes


def grupo(nivel):
    return lambda: [(Lutador(e, nivel), None, 1) for e in ESTILOS]


def bando(nivel, cats):
    def monta():
        time = [npc(nivel, c, i) for i, c in enumerate(cats)]
        if len(cats) > 2:  # chefe com dois aliados ou mais age 2 vezes
            time = [(x, m, 2 if c == 'Chefe' else a) for (x, m, a), c in zip(time, cats)]
        return time
    return monta


ENCONTROS = {
    'Normal (4 PA): 8 Soldados': ['Soldado'] * 8,
    'Normal (4 PA): 4 Comuns': ['Comum'] * 4,
    'Normal (4 PA): 1 Elite + 1 Comum + 1 Soldado': ['Elite', 'Comum', 'Soldado'],
    'Normal (4 PA): 1 Chefe': ['Chefe'],
    'Difícil (5 PA): 5 Comuns': ['Comum'] * 5,
    'Difícil (5 PA): 2 Elites': ['Elite'] * 2,
    'Difícil (5 PA): Chefe + 1 Comum': ['Chefe', 'Comum'],
    'Extrema (6 PA): 6 Comuns': ['Comum'] * 6,
    'Extrema (6 PA): 4 Veteranos': ['Veterano'] * 4,
    'Extrema (6 PA): 2 Elites + 1 Comum': ['Elite', 'Elite', 'Comum'],
    'Extrema (6 PA): Chefe + 2 Comuns': ['Chefe', 'Comum', 'Comum'],
}


def pct(x):
    return f'{x * 100:.0f}%'


def recupera(x):
    """Recuperação passiva; bloqueada nas transformações de Bijū (29.7)."""
    return min(x.teto, x.ch + (0 if x.modo and 'dreno' in x.modo else x.g))


def drena(x):
    """Troca de chakra da dominação (24.5). O jogador prudente desliga a forma antes de morrer."""
    d = (x.modo or {}).get('dreno', 0)
    if d:
        if x.ch <= d:
            x.modo = None
        else:
            x.ch -= d
    return x.modo


def autoteste():
    assert [bonus(i) for i in range(8)] == [2, 3, 4, 5, 6, 7, 8, 8]
    random.seed(1)
    assert 0.4 < taxa(um('taijutsu', 9), um('taijutsu', 9), 600)[0] < 0.6  # espelho
    assert taxa(um('taijutsu', 9), um('taijutsu', 1), 200)[0] > 0.95


def main(n):
    autoteste()
    random.seed(7)
    print('# Resultados do simulador\n')
    print(f'Gerado por `python regras/simulador.py {n}`. {n} lutas por célula. '
          'Modelo simplificado (sem posição nem controle): vale para comparar, não para prever.\n')

    print('Obs.: contra grupo de Grau 1, o Soldado conta 0,75 PA; no nível 1 a linha dos Soldados usa 5 em vez de 8.\n')
    print('## 1. Duelos entre estilos (vitória da linha)\n')
    for niv in NIVEIS:
        print(f'### Nível {niv}\n')
        print('| | ' + ' | '.join(ESTILOS) + ' | rodadas |\n|---' * 1 + '|---' * 5 + '|')
        for a in ESTILOS:
            r = [taxa(um(a, niv), um(b, niv), n) for b in ESTILOS]
            print(f'| {a} | ' + ' | '.join(pct(x[0]) for x in r) + f' | {sum(x[1] for x in r) / 4:.1f} |')
        print()

    print('## 2. Modos: um usuário contra um rival igual sem modo\n')
    print('| Modo | Nível | Vitória | Rodadas |\n|---|---|---|---|')
    for nome, (niv, m) in MODOS.items():
        est = 'ninjutsu' if nome.startswith('Sábio') else 'taijutsu'
        v, r, _ = taxa(um(est, niv, m), um(est, niv), n)
        print(f'| {nome} | {niv} | {pct(v)} | {r:.1f} |')

    print('\n## 3. Um usuário de modo contra uma dupla do mesmo nível\n')
    print('| Modo | Nível | Vitória |\n|---|---|---|')
    for nome, (niv, m) in MODOS.items():
        v = taxa(um('taijutsu', niv, m), lambda niv=niv: [(Lutador(e, niv), None, 1) for e in ('taijutsu', 'kenjutsu')], n)[0]
        print(f'| {nome} | {niv} | {pct(v)} |')

    print('\n## 4. Grupo de 4 contra os encontros do Livro IV\n')
    print('Vitória do grupo / média de personagens caídos.\n')
    print('| Encontro | ' + ' | '.join(f'Nv {x}' for x in NIVEIS) + ' |\n|---' + '|---' * 6 + '|')
    for nome, cats in ENCONTROS.items():
        r = [taxa(grupo(niv), bando(niv, cats[:5] if niv == 1 and cats == ['Soldado'] * 8 else cats), n) for niv in NIVEIS]
        print(f'| {nome} | ' + ' | '.join(f'{pct(x[0])} / {x[2]:.1f}' for x in r) + ' |')

    print('\n## 5. Peso do Vigor (taijutsu contra o padrão do nível)\n')
    print('| Vigor | ' + ' | '.join(f'Nv {x}' for x in NIVEIS) + ' |\n|---' + '|---' * 6 + '|')
    for p, d in enumerate(DADOS):
        print(f'| d{d} | ' + ' | '.join(pct(taxa(um('taijutsu', x, vig=p), um('taijutsu', x), n)[0]) for x in NIVEIS) + ' |')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3000)
