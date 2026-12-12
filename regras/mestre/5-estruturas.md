# Objetos, construções e cenários destrutíveis

Personagens esbarram em portas, árvores, paredes, mesas e pedras o tempo todo, e o mestre precisa resolver isso sem inventar números a cada sessão. Estas são **regras padrão** do Livro V; os valores são parâmetros que você pode ajustar à sua mesa. A vida estrutural é uma abstração de RPG, não a resistência de nenhum material real.

## 28. Vida estrutural

Objetos têm **VE (Vida Estrutural)**, separada dos PV de criaturas vivas. Cada objeto pode ter: VE máxima, VE atual, **RE (Redução de dano Estrutural)**, tamanho, resistências especiais, estado atual e consequência de destruição.

### 28.1. Objetos cotidianos

| Objeto | VE | RE |
|---|---|---|
| Garrafa | 1 | 0 |
| Janela comum | 2 | 0 |
| Vaso | 2 | 0 |
| Cadeira | 4 | 0 |
| Caixa pequena | 4 | 0 |
| Mesa pequena | 6 | 0 |
| Mesa grande | 10 | 1 |
| Armário comum | 10 | 1 |
| Armário resistente | 16 | 2 |
| Baú comum | 8 | 1 |
| Baú reforçado | 16 | 2 |
| Porta interna | 8 | 1 |
| Porta externa | 14 | 2 |
| Porta reforçada | 25 | 3 |
| Portão pesado | 40 | 4 |
| Árvore pequena | 12 | 1 |
| Árvore grande | 30 | 3 |
| Rocha grande | 35 | 4 |
| Estátua | 25 | 3 |

### 28.2. Construções e partes estruturais

| Estrutura | VE | RE |
|---|---|---|
| Divisória leve | 8 | 0 |
| Parede comum | 20 | 2 |
| Parede resistente | 35 | 3 |
| Parede fortificada | 60 | 5 |
| Telhado simples | 15 | 1 |
| Plataforma | 20 | 2 |
| Estrutura de ponte | 50 | 3 |
| Barreira de chakra | Conforme o jutsu | Conforme o jutsu |
| Estrutura sobrenatural | 80 ou mais | Conforme a ficha |

Construções grandes se dividem em **regiões narrativas** (uma parede, um andar, um vão de ponte). Não dê vida a cada tijolo.

### 28.3. Jutsus que destroem estruturas

Um jutsu que diz destruir cobertura, muros ou árvores destrói tudo o que tem **VE até 15** na área. Acima disso, desconte da VE o dano do jutsu menos a RE. Chegou a zero, a região se destrói.

## 29. Criando objetos que não estão na tabela

Escolha uma **categoria de durabilidade** e use o valor de referência.

| Categoria | VE de referência | RE |
|---|---|---|
| Extremamente frágil | 1 a 2 | 0 |
| Frágil | 3 a 5 | 0 |
| Comum | 6 a 12 | 0 a 1 |
| Resistente | 13 a 25 | 1 a 2 |
| Reforçado | 26 a 40 | 2 a 3 |
| Fortificado | 41 a 60 | 3 a 5 |
| Excepcional | 61 a 100 | Conforme a ficha |
| Lendário | Personalizado | Personalizado |

Assim qualquer objeto tem número em dez segundos, sem lista infinita.

## 30. Resolvendo dano estrutural

Use o dano normal do ataque ou da técnica e **desconte a RE**: **dano estrutural = maior valor entre 0 e (dano − RE)**.

**Exemplo 1.** Um golpe causa 12 de dano a uma porta reforçada (VE 25, RE 3). Perde 12 − 3 = **9** VE e fica com 16.

**Exemplo 2.** Um ninja com Taijutsu d8 e bônus +4 causa no máximo 12 em um golpe. Contra uma parede comum (VE 20, RE 2), um golpe de 12 tira 10. Dois golpes de 12 derrubam a parede (20 − 10 − 10 = 0). Um golpe de 4 contra uma parede fortificada (RE 5) tira **0**.

**Regras importantes:**
- Objetos **imóveis, acessíveis e sem ninguém defendendo-os** não exigem teste de acerto. Aplique o dano. **Um objeto carregado, vestido, empunhado, protegido por um personagem ou disputado** (uma porta que alguém segura, um pergaminho na mão de um inimigo) **não tem essa dispensa**: o ataque rola contra a defesa de quem o protege ou carrega, e as regras de defesa e de deterioração do Arsenal continuam valendo.
- Objetos não têm reação própria, salvo capacidades sobrenaturais.
- **Não aplique acerto em cheio automaticamente** contra objetos imóveis.
- Genjutsu e efeitos feitos só para seres vivos **não** causam dano estrutural.
- O jutsu precisa ser **compatível** com a interação (um jato de água não derruba uma estátua).
- Equipamentos e marionetes continuam usando as regras do Arsenal.
- **Barreiras de chakra** seguem a ficha do jutsu que as criou: **não some VE nem RE** a uma barreira que já tem mecanismo próprio de absorção ou resistência. A tabela só dá VE a uma barreira que o jutsu não descreve.
- Não duplique dano estrutural e **deterioração** quando os dois representarem o mesmo acontecimento.

## 31. Estados estruturais

| Vida restante | Estado |
|---|---|
| Acima de 75% | Íntegro |
| Acima de 50%, até 75% | Danificado |
| Acima de 25%, até 50% | Comprometido |
| Acima de 0%, até 25% | Crítico |
| 0 | Destruído ou inutilizado |

**Os estados são narrativos por padrão**: orientam o que você descreve (rachaduras, vigas gemendo), sem efeito mecânico. **Penalidades, perda de funcionamento e perigos adicionais só acontecem quando a ficha do objeto ou da estrutura os prevê** (por exemplo, uma ponte que, ao chegar a Crítico, vira um perigo de desabamento). Não faça de toda perda de VE um desabamento automático.

### Reparar estruturas

Um objeto ou estrutura que **não** está Destruído se repara assim. Uma **hora de trabalho** com o **material adequado** e um teste de **Conhecimento Ninja** (ou de uma perícia de ofício que o mestre aceite) contra a DT da categoria: Comum 8, Resistente 11, Reforçado 14, Fortificado ou Excepcional 17. **Objetos Frágeis e Extremamente frágeis** se reparam de forma **automática**, sem teste, com uma hora de trabalho e material adequado: recuperam toda a VE.

| Resultado | VE recuperada |
|---|---|
| Falha | 10% da VE máxima, arredondada para cima |
| Sucesso | 25% da VE máxima, arredondada para cima |
| Sucesso por 5 ou mais | 50% da VE máxima, arredondada para cima |

Sem material adequado, **metade** desses valores. Cada hora de trabalho exige novo teste, e ajudantes dão vantagem. Um objeto **Destruído** não se repara: **reconstrói-se**, com tempo e material de um projeto (dias para uma parede, semanas para uma ponte). **Jutsus que restauram estruturas** seguem a própria ficha e não somam com esta regra.

## 32. Construções desabando

Quando acontece um desabamento, use uma **ficha de perigo** do Livro IV.

| Gravidade narrativa | Dano sugerido |
|---|---|
| Pequenos destroços | 1d6 |
| Objeto pesado | 2d6 |
| Desabamento localizado | 3d6 |
| Grande desabamento | 4d6 |
| Colapso excepcional | 6d6 |

Conforme a ficha, o acontecimento também aplica condições existentes, como **Caído** ou **Preso**. Antes da cena, decida e anote:

- Os **sinais perceptíveis** do perigo.
- A **região** narrativa afetada.
- As **oportunidades de reação**.
- A **DT de resistência**.
- O **dano** e as condições.
- Se os **companheiros** podem ajudar.
- As **consequências** para o cenário.

Um desabamento que atinge várias pessoas é **um perigo de área**, não dezenas de fontes de dano independentes. Uma rolagem de resistência para cada criatura atingida, um dano só.

## 33. Objetos caindo

Para acontecimentos menores (armário, estante, pedra, parte do cenário caindo sobre alguém):

| Intensidade | Dano abstrato |
|---|---|
| Insignificante | Nenhum |
| Leve | 1d4 |
| Moderada | 1d6 |
| Alta | 2d6 |
| Severa | 3d6 |
| Excepcional | 4d6 ou ficha especial |

Esses acontecimentos usam as regras de **resistência** do perigo correspondente. A gravidade depende da **situação ficcional**, não de massa ou velocidade reais. Um vaso que cai da prateleira é leve; uma viga do telhado é severa.

## 34. Interação com o cenário

Situações sem técnica específica:

| Interação | Resolução possível |
|---|---|
| Levantar objeto | Atletismo + Força |
| Carregar objeto volumoso | Capacidade de carga (Livro III) |
| Escalar estrutura | Atletismo + atributo apropriado |
| Abrir passagem obstruída | Teste apropriado ou técnica; ou dano estrutural |
| Reparar construção | Conhecimento Ninja ou conhecimento profissional |
| Identificar instabilidade | Investigação + Intelecto |
| Ajudar personagem preso | Teste apropriado ou jutsu |
| Atravessar cenário instável | Desafio ambiental |
| Construir abrigo | Teste ou progresso narrativo |

Não exija rolagem quando a **capacidade do personagem já garante a ação**. Quem consegue subir paredes não rola para subir uma parede comum.
