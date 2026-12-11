# Figuras e diagramas dos Livros III e IV: entram depois de títulos já existentes, sem mudar nenhum texto.
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import diagramas as D
RAIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def fig(pasta,nome,alt,cap,ic=None):
    if not os.path.exists(os.path.join(RAIZ,'imagens',pasta,nome+'.webp')): return D.vinheta(ic,cap) if ic else ''   # sem a arte ainda: vinheta de ícones em tinta
    return f'  <figure class="fig"><img src="imagens/{pasta}/{nome}.webp" width="900" height="600" alt="{alt}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
L3={('1-inventario','## 1. Onde o equipamento fica'):fig('livro3','inventario','Um ninja ajoelhado, de costas, ao lado da mochila aberta com pergaminhos, bolsas, corda e ataduras','Cada coisa no seu lugar.'),
('2-armas','## 1. Categorias'):fig('livro3','armas','Um suporte de madeira com espadas embainhadas, lança, corrente e shuriken sobre um pano','Lâminas, hastes e arremesso.',ic=['katana', 'kunai', 'shuriken']),
('2-armas','## 2. Construtor de armas'):D.barras_h([('Pequena (P)',4,'PF 4 · d4 a d6 · 1 espaço'),('Média (M)',5,'PF 5 · d6 a d8 · 2 espaços'),('Grande (G)',6,'PF 6 · d8 · 3 espaços'),('Pesada (Pes)',7,'PF 7 · d10 · 3 espaços'),('Colossal (Col)',8,'PF 8 · d12 · 5 espaços')],'Tamanhos de arma: pontos de forja, dado e espaços','Quanto maior a arma, mais PF e mais espaço.',esc=12),
('1-inventario','## 2. Compartimentos'):D.barras_h([('Bolsa de coxa',2,'2 espaços'),('Bolsa de cintura',3,'3 espaços'),('Porta-pergaminhos',3,'3 pergaminhos'),('Mochila pequena',6,'6 espaços'),('Mochila de viagem',12,'12 espaços')],'Capacidade dos compartimentos principais','Quanto cabe em cada compartimento.',esc=14),
('3-armaduras','## 3. Catálogo'):D.barras_duplas([('Roupa reforçada',1,1),('Colete ninja leve',1,2),('Colete chunin',2,4),('Armadura de placas',3,3),('Armadura samurai',4,3)],'Armaduras: redução e líquido, do catálogo',('Redução','Líquido'),'Redução e líquido das armaduras do catálogo.',esc=5),
('3-armaduras','## 1. Como a armadura funciona'):fig('livro3','armaduras','Um colete leve e protetores de braço num suporte de madeira, uma mão ajustando a tira','Leve: tira um pedaço do dano.',ic=['colete', 'mascara']),
('5-chakra-selos-marionetes','## 1. Fluxo de chakra nas armas'):D.vinheta(['katana','shuriken','pergaminho'],'Chakra na lâmina, selo no papel.'),
('4-melhorias','## 8. Durabilidade e reparo'):D.vinheta(['kunai','katana','colete'],'Tudo se gasta; tudo se conserta.'),
('4-melhorias','## 1. Qualidade'):D.barras_h([('Improvisada',0.3,'0 PM · × 0,5'),('Comum',1,'1 PM · × 1'),('Superior',2,'2 PM · × 3'),('Especializada',3,'3 PM · × 6'),('Obra-prima',4,'4 PM · × 12')],'Qualidade: pontos de melhoria e multiplicador de preço','Melhorias (PM) e multiplicador de preço por qualidade.',esc=7),
('5-chakra-selos-marionetes','## 3. Marionetes'):fig('livro3','marionetes','Um ninja de costas controla uma marionete de madeira com fios brilhantes de chakra','Fios de chakra.',ic=['marionete', 'pergaminho'])}
L4={('0-npcs','## 1. As seis classificações'):fig('livro4','npcs','Uma multidão de soldados encapuzados em formação diante de um único ninja, num campo aberto','Muitos contra um.'),
('0-npcs','## 3. Categorias e Pontos de Ameaça'):D.barras_h([('Figurante',0.25,'0,25'),('Soldado',0.5,'0,5'),('Comum',1,'1'),('Veterano',1.5,'1,5'),('Elite',2,'2'),('Minichefe',3,'3'),('Chefe',4,'4'),('Chefe de arco',6,'6'),('Lendário',8,'8 ou mais')],'Pontos de Ameaça iniciais por categoria','PA iniciais de cada categoria.',esc=10),
('2-encontros','## 1. Orçamento de ameaça'):D.vinheta(['balanca','mascara','dado'],'O orçamento é a balança do encontro.'),
('2-encontros','## 2. Diferença de Grau'):D.grau_escada('Multiplicador de PA por diferença de Grau','Cada Grau de diferença dobra ou divide o PA.'),
('2-encontros','## 4. Composições'):D.vinheta(['mascara','kunai','torre'],'Monte o encontro peça a peça.'),
('5-equipe-rivais','## 2. Relações'):D.barras_h([('Sincronia 0 ou menos',0.3,'cooperação normal'),('Sincronia +1',1,'manobras da formação'),('Sincronia +2',2,'vantagem em 1 combinação'),('Sincronia +3',3,'bônus à escolha')],'Benefícios por nível de Sincronia','Sincronia: quanto a equipe aprendeu a lutar junta.',esc=3.5),
('5-equipe-rivais','## 5. Rivais e inimigos recorrentes'):D.vinheta(['mascara','katana','kunai'],'Um rival também evolui.'),
('8-recompensas-bestiario','## 3. Bestiário de referência'):D.vinheta(['mascara','kunai','ferradura','katana'],'Bestiário de referência.'),
('3-chefes','## 8. Pontos de Chefe'):D.vinheta(['dado','mascara','torre'],'Pontos de Chefe: o fôlego do chefe.'),
('4-aliados','## 4. Plano de Desenvolvimento'):D.vinheta(['pergaminho','kunai','fogueira'],'Treino entre as missões.'),
('3-chefes','## 1. Tipos de fase'):fig('livro4','chefes','Uma besta gigante mascarada em três formas sobrepostas, cada uma maior, e um grupo pequeno de ninjas embaixo','Cada fase, uma forma.',ic=['mascara', 'torre']),
('3-chefes','## 3. Distribuição da vida'):D.fases([('Forma normal',22),('Estágio 1',31),('Estágio 2',37)],90,'Marca da Maldição: vida de cada fase','Vida por fase de um chefe de arco de 3 fases (exemplo do capítulo).'),
('4-aliados','## 1. Categorias'):fig('livro4','aliados','Quatro ninjas sentados em volta de uma fogueira pequena, estudando um mapa','Uma equipe, uma campanha.',ic=['fogueira', 'pergaminho', 'mascara']),
('6-perigos','## 1. Tipos'):fig('livro4','perigos','Um ninja salta sobre uma ponte de cordas desabando num desfiladeiro, com etiquetas explosivas ao redor','O terreno também ataca.',ic=['ponte', 'etiqueta', 'kunai']),
('7-minigames','## 1. Componentes'):fig('livro4','minigames','Dois ninjas ajoelhados diante de uma mesa baixa com pergaminhos, peças e uma ampulheta, vistos de cima','Um desafio montado peça por peça.',ic=['dado', 'ampulheta', 'pergaminho']),
('7-minigames','## 2. Estruturas'):D.progresso_risco('Barra de progresso e barra de risco lado a lado','As duas barras: avançar rápido ou reduzir risco.')}
def inject(t,f,tabela):
    for (ff,h),html in tabela.items():
        if ff==f and html:
            i=t.index(h);j=t.index('\n',i)
            tok=f'@@{ff}|{h[:6]}@@'
            t=t[:j+1]+'\n'+tok+'\n'+t[j+1:]
    return t
def finish(h,f,tabela):
    for (ff,hh),html in tabela.items():
        if ff==f and html:
            tok=f'@@{ff}|{hh[:6]}@@'
            h=h.replace(f'<p>{tok}</p>',html)
    return h
