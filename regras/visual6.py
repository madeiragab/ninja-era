# Camada visual do Livro Extra: resumos, diagramas e destaques. Só reorganiza e ilustra; não muda regra.
import re,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import diagramas as D
from diagramas import INK,AZ,VM,TX,t,_fig,ICONES
def estados():
    def cx(x,y,w,h,n,sub,f='#ece6d8'):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{f}" stroke="{INK}" stroke-width="2"/>'+t(x+w/2,y+22,n,15,INK,'middle',700)+t(x+w/2,y+38,sub,11,TX,'middle',400,True)
    ar=lambda d,c=INK,da='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.2" {da} marker-end="url(#a)"/>'
    b=f'<defs><marker id="a" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>'
    b+=cx(20,95,120,50,'Livre','ficha completa')+cx(240,95,120,50,'Derrotada','0 PV','#e8d9d4')+cx(460,28,120,50,'Selada','em um hospedeiro','#d6e2ec')+cx(460,162,120,50,'Dissipada','sem corpo','#ddd')
    b+=ar('M140 108H238')+t(190,102,'chega a 0 PV',11,TX,'middle',400,True)
    b+=ar('M238 134H142',VM,'stroke-dasharray="5 4"')+t(190,154,'10 rodadas: volta',10.5,VM,'middle',400,True)+t(190,167,'com 25% dos PV',10.5,VM,'middle',400,True)
    b+=ar('M360 104L458 62')+t(425,100,'selamento',11,AZ,'middle',700)+t(425,113,'8 de Progresso',10.5,TX,'middle',400,True)
    b+=ar('M360 136L458 178')+t(392,190,'3 Ferimentos Graves',10.5,TX,'middle',400,True)
    b+=ar('M520 28C520 -6 80 -6 80 93')+t(300,2,'extração (10 de Progresso): volta com 25% dos PV e do chakra',11,TX,'middle',400,True)
    b+=ar('M520 212C520 244 80 244 80 147')+t(300,244,'renascimento: 12 + 2d12 meses (14 a 36)',11,TX,'middle',400,True)
    return _fig(278,'Os quatro estados de uma Bijū e como passam de um a outro','<g transform="translate(0,18)">'+b+'</g>','Estados de uma Bijū.')
def patamares():
    n=['Contenção','Vazamento','I Parcial','I Interm.','I Avanç.','II Parcial','II Interm.','II Avanç.','Libertação'];v=[0,0,4,8,12,16,24,32,0]
    b='';base=150
    for i,(nm,c) in enumerate(zip(n,v)):
        x=18+i*63;h=max(10,int(c*3.2)) if i<8 else 10;cor=INK if i==8 else (AZ if i<5 else VM)
        if i<2: cor='#8a8a80'
        b+=f'<rect x="{x}" y="{base-h}" width="52" height="{h}" rx="3" fill="{cor}" opacity="0.88"/>'+t(x+26,base-h-6,('✕' if i==8 else str(c)),13,INK,'middle',700)+t(x+26,base+16,nm,10.5,INK)
    b+=f'<path d="M12 {base}H590" stroke="{INK}" stroke-width="1.5"/>'
    b+=f'<rect x="130" y="188" width="12" height="12" fill="{AZ}"/>'+t(148,198,'Estágio I: o jogador age',11.5,INK,'start')+f'<rect x="318" y="188" width="12" height="12" fill="{VM}"/>'+t(336,198,'Estágio II: o mestre age',11.5,INK,'start')
    b+=t(300,18,'chakra liberado acumulado em cada patamar',12.5,TX,'middle',400,True)
    return _fig(212,'Patamares de manifestação com o chakra liberado em cada um',b,'Cada falha na contenção sobe um degrau; cada sucesso desce um.')
def relacao():
    seg=[(4,'Hostilidade extrema','−10 a −7'),(3,'Hostilidade','−6 a −4'),(3,'Desconfiança','−3 a −1'),(1,'Neutro','0'),(3,'Tolerância','+1 a +3'),(3,'Respeito','+4 a +6'),(3,'Confiança','+7 a +9'),(1,'Coop.','+10')]
    cols=['#7a1914','#a8231c','#c4564c','#b8b0a0','#7ea1bd','#4f84ab','#2d6390','#1a3f5e'];x=24;u=552/21;b=''
    for i,((w,nm,r),c) in enumerate(zip(seg,cols)):
        ww=w*u;b+=f'<rect x="{x:.1f}" y="40" width="{ww-2:.1f}" height="34" rx="3" fill="{c}"/>'
        if w>=3: b+=t(x+ww/2-1,62,r,11.5,'#fff','middle',700)
        b+=t(x+ww/2-1,92+(14 if i%2 else 0),nm if w>=3 else (nm+' '+r),10.5,INK)
        x+=ww
    b+=t(24,24,'início do Jinchūriki: −10',12,VM,'start',700)+t(576,24,'+10: cooperação completa',12,AZ,'end',700)
    return _fig(130,'Escala de relacionamento com a Bijū, de −10 a +10',b,'O relacionamento nunca começa acima de −10.')
def jornada():
    def bx(x,y,w,h,a,c='',f='#ece6d8'):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{f}" stroke="{INK}" stroke-width="2"/>'+t(x+w/2,y+22,a,13.5,INK,'middle',700)+(t(x+w/2,y+40,c,11,TX,'middle',400,True) if c else '')
    ar=lambda d:f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.2" marker-end="url(#a)"/>'
    b=f'<defs><marker id="a" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>'
    b+=bx(8,82,118,56,'Selamento','relação −10')+bx(150,82,118,56,'Autodomínio','Desafio do Eu')+bx(310,20,150,60,'Cooperação','aproximação até +10',f='#d6e2ec')+bx(310,140,150,60,'Subjugação','disputa interna',f='#e8d9d4')+bx(490,82,104,56,'Níveis 1 a 3','RAB e técnicas')
    b+=ar('M126 110H148')+ar('M268 100L308 62')+ar('M268 120L308 160')+ar('M460 50L520 80')+ar('M460 170L520 140')
    b+=t(385,100,'ou',13,VM,'middle',700)+t(385,213,'Nível 3 só após o treinamento',10.5,TX,'middle',400,True)
    return _fig(222,'Caminho do Jinchūriki: do selamento à transformação completa',b,'Dois caminhos levam à mesma reserva de chakra e às mesmas formas.')
def relacao_inv():
    seg=[(1,'Inimizade','−5'),(2,'Hostilidade','−4 a −3'),(2,'Desconfiança','−2 a −1'),(1,'Neutro','0'),(2,'Respeito','+1 a +2'),(2,'Confiança','+3 a +4'),(1,'Lealdade','+5')]
    cols=['#7a1914','#a8231c','#c4564c','#b8b0a0','#7ea1bd','#2d6390','#1a3f5e'];x=24;u=552/11;b=''
    for i,((w,nm,r),c) in enumerate(zip(seg,cols)):
        ww=w*u;b+=f'<rect x="{x:.1f}" y="30" width="{ww-2:.1f}" height="34" rx="3" fill="{c}"/>'+t(x+ww/2-1,52,r,11.5,'#fff','middle',700)+t(x+ww/2-1,82+(14 if i%2 else 0),nm,10.5,INK)
        x+=ww
    return _fig(120,'Escala de relacionamento com uma invocação, de −5 a +5',b,'O relacionamento é individual e vai de −5 a +5.')
BIJU=[('Shukaku (1)',180,52),('Matatabi (2)',165,56),('Isobu (3)',220,60),('Son Gokū (4)',210,64),('Kokuō (5)',195,68),('Saiken (6)',215,72),('Chōmei (7)',185,76),('Gyūki (8)',240,80),('Kurama (9)',250,84)]
FIG={
'energia':{1:[D.barras_h([('Vigor d4',2,'2 EN'),('Vigor d6',3,'3 EN'),('Vigor d8',4,'4 EN'),('Vigor d10',5,'5 EN'),('Vigor d12',6,'6 EN')],'Energia Natural absorvida por rodada de concentração, conforme o Vigor natural','EN absorvida por rodada de concentração.',esc=8)]},
'transformacoes':{2:[D.barras_duplas([('Marca I',2,1),('Marca II',4,3),('Sábio Imperfeito',5,3),('Sábio Perfeito',6,2)],'As quatro transformações: passos de atributo e manutenção em EN',('Passos de atributo','Manutenção (EN)'),'As quatro formas lado a lado.',esc=7)]},
'sabio':{4:[D.fases([('Percepção',3),('Absorção',3),('Resistência',3),('Equilíbrio',5)],14,'Aprendizado do Modo Sábio em quatro etapas','Sucessos necessários em cada etapa do aprendizado','As etapas são sequenciais.',rot='sucessos necessários')]},
'biju':{1:[estados()],2:[D.barras_duplas(BIJU,'PV e chakra máximos das nove Bijū, entre parênteses o número de caudas',('PV máximos','Chakra máximo'),'PV e chakra das nove Bijū.',esc=260)]},
'selamento':{7:[D.fases([('Preparar o selo',2),('Transferir chakra',3),('Estabilizar',3)],8,'Selamento em três etapas','Progresso necessário em cada etapa do selamento','Risco limite: 4. Falhas totais definem a qualidade do selo.',rot='progresso total')],9:[D.fases([('Desfazer o selo',3),('Separar o chakra',4),('Concluir',3)],10,'Extração em três etapas','Progresso necessário em cada etapa da extração','Risco limite: 4. Tempo: 15 rodadas.',rot='progresso total')]},
'jinchuriki':{12:[D.barras_h([('Abalo moderado',8,'DT 8'),('Humilhação',11,'DT 11'),('Aliado ferido grave',14,'DT 14'),('PV a 25% ou menos',14,'DT 14'),('Risco de morte',17,'DT 17'),('Morte de aliado',17,'DT 17'),('Morte de amigo',20,'DT 20'),('Morte: pessoa-chave',23,'DT 23')],'Dificuldade da contenção para cada gatilho de vazamento','Quanto mais grave o gatilho, mais alta a DT.',cor=VM,esc=26)],13:[patamares()]},
'dominio':{20:[jornada()],21:[relacao()]},
'categorias':{4:[D.barras_h([('I · Menor',2,'2 chakra'),('II · Básica',4,'4 chakra'),('III · Intermediária',6,'6 chakra'),('IV · Superior',10,'10 chakra'),('V · Elite',16,'16 chakra'),('VI · Lendária',24,'24 chakra')],'Custo de invocação por categoria','Custo de chakra para invocar cada categoria.',esc=28)]},
'vinculo':{9:[relacao_inv()],10:[D.barras_h([('−4 a −3',17,'DT 17'),('−2 a −1',14,'DT 14'),('0',11,'DT 11'),('+1 a +2',8,'DT 8'),('+3 a +5',5,'DT 5 (ordens de risco)')],'DT do teste de cooperação por relacionamento','Quanto melhor o relacionamento, mais baixa a DT. Em −5, a criatura recusa.',cor=VM,esc=20)]},
'criador':{14:[D.barras_duplas([('I',8,2),('II',16,4),('III',28,8),('IV',42,12),('V',62,18),('VI',90,24)],'PV e chakra base por categoria de invocação',('PV base','Chakra base'),'PV e chakra base por categoria (função Combate).',esc=100)]},
'capacidades':{24:[D.barras_h([('I → II',3,'3 marcos'),('II → III',4,'4 marcos'),('III → IV',5,'5 marcos'),('IV → V',6,'6 marcos'),('V → VI',8,'8 marcos')],'Marcos necessários para evoluir de categoria','No máximo um marco por criatura a cada interlúdio.',esc=9)]},
'rab':{27:[D.barras_h([('Humana',10,'10'),('Nível 1',24,'24'),('Nível 2 Básico',35,'35'),('Nível 2 Avançado',47,'47'),('Nível 3',58,'58')],'RAB acessível por forma, para um Jinchūriki de Kurama','Exemplo: RAB acessível de um Jinchūriki de Kurama (máximo 58).',esc=64)]},
}
RES={
'npcs':('mascara',['NPC e chefe <b>não usam</b> EN, PMa, RAB nem minigames: cada sistema vira um <b>pacote de PT</b>.','Marca, Modo Sábio e Jinchūriki são <b>formas</b> (troca de passos, redução, duração); cada forma extra soma +0,5 PA.','Contrato de invocação custa 1 PT: a criatura é um NPC da categoria equivalente, chamada com a Ação e uma carga.']),
'contratos':('etiqueta',['O <b>contrato</b> é dado pelo mestre; não vem de Grau, patente nem de aprender o Kuchiyose.','O <b>Kuchiyose</b> é Rank C, aprendido uma vez, sem Grau mínimo.','O custo em chakra depende da <b>criatura</b>; o Domínio da técnica reduz até 2.']),
'categorias':('dado',['Seis categorias, de <b>I (2 chakra)</b> a <b>VI (24 chakra)</b>.','No máximo <b>2 invocações</b> ao mesmo tempo; V e VI ocupam os dois espaços.','A criatura tem <b>reserva própria</b> de chakra e não pode Forçar Chakra.']),
'vinculo':('balanca',['A criatura <b>não é controlada</b>: um teste de cooperação (Influência + Espírito) decide se aceita o objetivo.','O relacionamento é individual, de −5 a +5; ganhos de até 2 por interlúdio.','Sem manutenção por rodada: a invocação dura até a cena acabar, a dispensa ou a derrota.']),
'criador':('dado',['O mestre monta a criatura por <b>categoria, função e orçamento</b>.','Funções: Apoio, Suporte e Combate; elas mudam PV e chakra.','Traços usam Pontos de Traço (Livro IV); técnicas seguem os PP do Livro II.']),
'capacidades':('katana',['Modelos prontos de técnicas de Apoio, Suporte e Combate.','Regras de <b>transporte e montaria</b> por tamanho da criatura.','Criaturas evoluem por <b>marcos próprios</b>, independentes do invocador.']),
'familias':('pergaminho',['Dez famílias: sapos, serpentes, lesmas, cães, macacos, falcões, tartarugas, aranhas, salamandras e doninhas.','Três fichas completas servem de modelo.','O mestre pode criar famílias originais.']),
'consulta3':('balanca',['Interações com clones, Senjutsu, Marca, Jinchūriki e invocações coletivas, mais tabelas e a ficha.']),
'energia':('fogueira',['A <b>Energia Natural (EN)</b> é uma reserva própria, separada do chakra.','O máximo é o <b>menor</b> entre o Vigor e o Chakra naturais.','Recupera-se por concentração; com a Marca ativa, não há recuperação.']),
'transformacoes':('dado',['Quatro formas: <b>Marca I, Marca II, Sábio Imperfeito, Sábio Perfeito</b>.','Cada uma dá passos de atributo e cobra manutenção em EN.','A <b>potencialização</b> gasta EN para dar Potência, Precisão, Alcance, Proteção ou Duração.']),
'sabio':('pergaminho',['Aprender exige <b>14 sucessos</b> em 4 etapas, e a falha pode causar Petrificação.','Dois estágios: Imperfeito (manutenção 3 EN) e Perfeito (2 EN).','O personagem pode criar <b>poderes sábios</b> e <b>Clones Sábios</b>.']),
'marca':('mascara',['A Marca é aplicada por <b>minigame</b> e tem dois estágios.','Sem EN, a Marca consome PV; ao esgotar o chakra, ativa sozinha.','A Marca II causa <b>Refluxo</b> ao desativar e existe a condição <b>Cansado</b>.']),
'consulta':('balanca',['Limites gerais, tabelas de consulta e o registro de transformação.']),
'biju':('fogueira',['Toda Bijū é <b>Lendária, Colossal, Grau 5</b>, com 4 Pontos de Chefe por rodada.','Tem ficha própria, nove ao todo, e <b>não pode Forçar Chakra</b>.','Estados: Livre, Derrotada, Selada e Dissipada.']),
'selamento':('etiqueta',['Uma Bijū derrotada fica <b>10 rodadas</b> disponível; depois volta com 25% dos PV.','Selar exige <b>8 de Progresso</b> antes de 4 de Risco; as falhas definem a qualidade do selo.','Extrair exige 10 de Progresso. Uma Bijū dissipada renasce em 14 a 36 meses.']),
'jinchuriki':('mascara',['O Jinchūriki ganha chakra pessoal adicional igual ao <b>número de caudas</b>.','Gatilhos emocionais provocam o <b>vazamento</b>, com DT de 8 a 23.','Os patamares vão de I (o jogador age) a II (o mestre age) e à libertação.']),
'contencao':('balanca',['No Estágio II, o <b>mestre</b> controla o corpo e rola 1d6 por turno.','Recuperar o controle deixa o personagem com <b>no máximo 5 PV</b>, um Ferimento Grave e 3 dias de Exaustão.','Passar do último patamar é a <b>libertação</b>: o hospedeiro morre.']),
'dominio':('ampulheta',['Todo Jinchūriki começa com relacionamento <b>−10</b>.','O <b>autodomínio</b> é obrigatório para os dois caminhos.','<b>Cooperação</b> exige +10; <b>subjugação</b> exige vencer a disputa interna.']),
'rab':('dado',['A <b>RAB</b> é a reserva da Bijū, de 42 a 58 pontos (40 + 2 por cauda).','O acesso depende da forma: 10 na humana e 100% no Nível 3.','Manutenção: <b>2, 4, 6 e 8 RAB</b> na dominação; <b>1, 3, 5 e 6</b> na cooperação (8 sem treino).','Na dominação, a Bijū cobra <b>chakra pessoal</b>: 1 a cada 4 RAB.']),
'regen':('balanca',['A regeneração por turno vai de <b>1 PV</b> (vazamento inicial) a <b>4 PV</b> (Estágio I Avançado e Nível 1).','No <b>Estágio II</b> e nos Níveis 2 e 3 não há regeneração, mas só o Estágio II involuntário fere o corpo.','Nunca remove Ferimento Grave nem refaz membro.']),
'novabiju':('dado',['O mestre cria Bijū com <b>caudas</b> (1 a 9), atributos, <b>PT</b> de peculiaridades e um repertório de técnicas.','O hospedeiro recebe só <b>6 PT</b> de benefícios, mais elementos e Kekkei Genkai.','O Jūbi não é jogável.']),
'portoes':('balanca',['Cada portão exige <b>treinamento próprio</b>, em ordem, com requisitos de dados naturais.','Abrir é Ação Bônus e sem chakra; o custo é <b>PV por turno</b> e consequências no fim.','O <b>oitavo portão</b> é irreversível e mata o usuário.']),
'tecportoes':('mascara',['Técnicas dos portões gastam <b>PV</b>, não chakra, e valem <b>uma por turno</b>.','Lótus, Pavão da Manhã e Tigre Diurno abrem com o portão.','No oitavo: 4 Movimentos, sem cura, 3 turnos e Yagai.']),
'criaportoes':('dado',['Cada portão mínimo dá um <b>orçamento de PP</b>, um teto de dados e um custo mínimo em PV.','No máximo <b>duas condições</b> por técnica.','Aprender usa minigame de interlúdio.']),
'conportoes':('pergaminho',['Cinco exemplos, compatibilidade com outros sistemas e ficha de registro.']),
'evolucao':('ampulheta',['Toda linhagem evolui pelos mesmos <b>seis estágios</b>, em ordem.','Toda forma final soma <b>17 PL</b> de estágios e uma Técnica suprema.','Rinnegan e Tenseigan saem do mesmo orçamento.']),
'transplante':('balanca',['Cirurgião e paciente fazem <b>um teste cada</b> no interlúdio.','Quem não é da linhagem <b>não desliga</b> o olho.','Olhos de parente levam ao <b>estágio 5</b>.']),
'byakugo':('dado',['A reserva guarda até <b>32 de chakra</b>, 8 por interlúdio.','Liberado: força, chakra extra e <b>5 PV por turno</b>.','Fechar custa 1 dia de Exaustão.']),
'consulta2':('pergaminho',['Treinamento do Nível 3, peculiaridades de cada Bijū, criação de técnicas e tabelas de consulta.']),
}
def arte(c,alt,cap):
    return f'  <figure class="fig"><img src="imagens/{c}.webp" width="900" height="600" alt="{alt}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
for _sid,_n,_c,_alt,_cap in (
    ('energia',1,'manual/chakra','Mãos fazendo um selo com energia girando em volta','Antes da Natureza, o próprio chakra.'),
    ('sabio',4,'extra/sabio','Um velho ninja eremita medita numa pedra enquanto a energia da natureza corre para o corpo','Ouvir o mundo antes de tomar dele.'),
    ('marca',7,'extra/marca','Um ninja ajoelhado segura o ombro enquanto marcas negras se espalham pela pele','A marca cobra quando o corpo já não tem.'),
    ('biju',1,'extra/biju','Uma fera colossal de galhada e sete caudas diante de ninjas num penhasco','Lendária, colossal.'),
    ('selamento',7,'livro2/fuinjutsu','Um pergaminho se desenrola com selos e correntes em volta de um jarro','Selar é um trabalho de equipe.'),
    ('jinchuriki',11,'extra/jinchuriki','Um jovem ninja envolto num manto de chakra em forma de garras e chifres','O poder que vaza não pede licença.'),
    ('contratos',1,'extra/invocacao','Um ninja em pé sobre uma garça gigante que surge da fumaça','O contrato vem antes da técnica.'),
    ('portoes',1,'extra/portoes','Um lutador firma os punhos enquanto oito anéis de luz explodem em volta','O corpo como última arma.')):
    FIG.setdefault(_sid,{}).setdefault(_n,[]).append(arte(_c,_alt,_cap))
FIG['dominio'][24]=[D.barras_h([('1 a 4 RAB',1,'1 chakra'),('5 a 8',2,'2 chakra'),('9 a 12',3,'3 chakra'),('13 a 16',4,'4 chakra'),('17 a 20',5,'5 chakra'),('21 a 24',6,'6 chakra')],'Chakra pessoal que a Bijū consome por turno na dominação, conforme a RAB usada','Na dominação, cada turno com RAB cobra chakra pessoal.',cor=VM,esc=7)]
FIG['dominio'][25]=[D.barras_duplas([('Nível 1',2,1),('Nível 2 Básico',4,3),('Nível 2 Avançado',6,5),('Nível 3 treinado',8,6)],'Manutenção em RAB por forma, na dominação e na cooperação',('Dominação','Cooperação'),'A cooperação custa menos RAB em todas as formas.',esc=9)]
def icone(n): return f'<svg viewBox="0 0 60 60" width="46" height="46" aria-hidden="true">{ICONES[n]}</svg>'
def resumo(sid):
    ic,l=RES[sid]
    return f'  <aside class="resumo">{icone(ic)}<div><b>Em resumo</b><ul>'+''.join(f'<li>{x}</li>' for x in l)+'</ul></div></aside>'
def prep(md,sid):
    L=md.split('\n');out=[];fig=FIG.get(sid,{})
    for i,l in enumerate(L):
        out.append(l)
        if i==0: out.append(f'\n@@R|{sid}@@')
        m=re.match(r'## (\d+)\. ',l)
        if m and int(m.group(1)) in fig: out.append(f'\n@@F|{sid}|{m.group(1)}@@')
    return '\n'.join(out)
def finish(h,sid):
    h=h.replace(f'<p>@@R|{sid}@@</p>',resumo(sid))
    for n,fs in FIG.get(sid,{}).items(): h=h.replace(f'<p>@@F|{sid}|{n}@@</p>','\n'.join(fs))
    assert '@@' not in h,sid
    h=re.sub(r'<p>(<b>Exemplo)',r'<p class="ex">\1',h)
    h=re.sub(r'<p>(<b>[^<=]{3,60} = [^<]+</b>)</p>',r'<p class="formula">\1</p>',h)
    h=re.sub(r'<p>(<b>Sucesso:</b>)',r'<p class="ok">\1',h)
    h=re.sub(r'<p>(<b>(?:Falha|Falha ou ausência de tentativa|Tempo esgotado):</b>)',r'<p class="ko">\1',h)
    return h
CSSV='''<style>
.resumo{display:flex;gap:14px;align-items:flex-start;margin:6px 0 16px;padding:12px 16px;border:1.5px solid var(--tinta);border-left:6px solid var(--selo);border-radius:4px;background:#0000000a;break-inside:avoid}
.resumo svg{flex:none;margin-top:2px}.resumo b{color:var(--selo);letter-spacing:.04em;text-transform:uppercase;font-size:12.5px}
.resumo ul{margin:4px 0 0;padding-left:18px}.resumo li{margin:2px 0}
p.ex{margin:8px 0;padding:8px 12px;border-left:4px solid #2d6390;background:#2d639014}
p.formula{margin:10px 0;padding:8px 14px;text-align:center;border:1.5px dashed var(--tinta);border-radius:4px;background:#00000008}
p.ok,p.ko{margin:6px 0;padding:5px 10px;border-radius:3px}
p.ok{background:#2d639018;border-left:4px solid #2d6390}p.ko{background:#a8231c14;border-left:4px solid #a8231c}
h3::before{content:"◆";color:var(--selo);font-size:.7em;margin-right:.45em;vertical-align:.12em}
</style>'''
