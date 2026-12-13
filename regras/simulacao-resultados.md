# Resultados do simulador

Gerado por `python regras/simulador.py 3000`. 3000 lutas por célula. Modelo simplificado (sem posição nem controle): vale para comparar, não para prever.

Obs.: contra grupo de Grau 1, o Soldado conta 0,75 PA; no nível 1 a linha dos Soldados usa 5 em vez de 8.

## 1. Duelos entre estilos (vitória da linha)

### Nível 1

| | taijutsu | kenjutsu | bukijutsu | ninjutsu | rodadas |
|---|---|---|---|---|---|
| taijutsu | 50% | 68% | 49% | 64% | 4.5 |
| kenjutsu | 32% | 50% | 32% | 45% | 3.9 |
| bukijutsu | 52% | 66% | 49% | 63% | 4.5 |
| ninjutsu | 37% | 56% | 36% | 49% | 3.3 |

### Nível 5

| | taijutsu | kenjutsu | bukijutsu | ninjutsu | rodadas |
|---|---|---|---|---|---|
| taijutsu | 51% | 53% | 58% | 40% | 3.6 |
| kenjutsu | 48% | 51% | 55% | 39% | 3.6 |
| bukijutsu | 43% | 47% | 49% | 36% | 3.7 |
| ninjutsu | 61% | 63% | 66% | 51% | 3.4 |

### Nível 9

| | taijutsu | kenjutsu | bukijutsu | ninjutsu | rodadas |
|---|---|---|---|---|---|
| taijutsu | 51% | 64% | 60% | 68% | 3.3 |
| kenjutsu | 35% | 50% | 47% | 52% | 3.2 |
| bukijutsu | 40% | 54% | 49% | 61% | 3.5 |
| ninjutsu | 33% | 48% | 39% | 50% | 3.5 |

### Nível 13

| | taijutsu | kenjutsu | bukijutsu | ninjutsu | rodadas |
|---|---|---|---|---|---|
| taijutsu | 50% | 67% | 62% | 46% | 4.2 |
| kenjutsu | 34% | 50% | 45% | 33% | 4.1 |
| bukijutsu | 37% | 56% | 50% | 41% | 4.4 |
| ninjutsu | 51% | 67% | 60% | 50% | 4.3 |

### Nível 17

| | taijutsu | kenjutsu | bukijutsu | ninjutsu | rodadas |
|---|---|---|---|---|---|
| taijutsu | 51% | 56% | 62% | 40% | 4.2 |
| kenjutsu | 44% | 50% | 51% | 36% | 4.4 |
| bukijutsu | 42% | 45% | 49% | 35% | 4.4 |
| ninjutsu | 61% | 64% | 65% | 48% | 5.0 |

### Nível 20

| | taijutsu | kenjutsu | bukijutsu | ninjutsu | rodadas |
|---|---|---|---|---|---|
| taijutsu | 50% | 68% | 59% | 68% | 4.6 |
| kenjutsu | 34% | 51% | 43% | 51% | 4.5 |
| bukijutsu | 39% | 57% | 50% | 60% | 4.8 |
| ninjutsu | 34% | 49% | 41% | 50% | 5.5 |

## 2. Modos: um usuário contra um rival igual sem modo

| Modo | Nível | Vitória | Rodadas |
|---|---|---|---|
| Marca I | 5 | 82% | 3.4 |
| Marca II | 9 | 88% | 2.9 |
| Sábio imperfeito | 9 | 68% | 4.3 |
| Sábio perfeito | 13 | 72% | 4.7 |
| Bijū Nível 1 | 9 | 93% | 3.0 |
| Bijū II Básico | 13 | 92% | 3.7 |
| Bijū II Avançado | 13 | 95% | 3.4 |
| Bijū Nível 3 | 17 | 95% | 3.2 |
| Byakugō | 9 | 79% | 3.2 |
| Portão 1 | 5 | 81% | 3.4 |
| Portão 2 | 5 | 82% | 3.4 |
| Portão 3 | 9 | 73% | 2.9 |
| Portão 4 | 9 | 90% | 2.6 |
| Portão 5 | 13 | 92% | 2.9 |
| Portão 6 | 17 | 93% | 2.5 |
| Portão 7 | 20 | 90% | 2.6 |
| Portão 8 | 20 | 97% | 2.1 |

## 3. Um usuário de modo contra uma dupla do mesmo nível

| Modo | Nível | Vitória |
|---|---|---|
| Marca I | 5 | 17% |
| Marca II | 9 | 19% |
| Sábio imperfeito | 9 | 27% |
| Sábio perfeito | 13 | 24% |
| Bijū Nível 1 | 9 | 40% |
| Bijū II Básico | 13 | 31% |
| Bijū II Avançado | 13 | 37% |
| Bijū Nível 3 | 17 | 32% |
| Byakugō | 9 | 14% |
| Portão 1 | 5 | 15% |
| Portão 2 | 5 | 16% |
| Portão 3 | 9 | 10% |
| Portão 4 | 9 | 30% |
| Portão 5 | 13 | 24% |
| Portão 6 | 17 | 23% |
| Portão 7 | 20 | 15% |
| Portão 8 | 20 | 31% |

## 4. Grupo de 4 contra os encontros do Livro IV

Vitória do grupo / média de personagens caídos.

| Encontro | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| Normal (4 PA): 8 Soldados | 99% / 0.5 | 98% / 0.9 | 97% / 0.7 | 100% / 0.4 | 100% / 0.1 | 100% / 0.2 |
| Normal (4 PA): 4 Comuns | 98% / 0.6 | 97% / 0.9 | 92% / 1.2 | 99% / 0.7 | 100% / 0.4 | 100% / 0.5 |
| Normal (4 PA): 2 Elites | 74% / 2.0 | 87% / 1.5 | 81% / 1.7 | 94% / 1.1 | 98% / 0.8 | 97% / 0.8 |
| Normal (4 PA): 1 Chefe | 93% / 1.3 | 96% / 1.0 | 89% / 1.3 | 95% / 1.1 | 97% / 0.9 | 94% / 1.1 |
| Difícil (6 PA): 6 Comuns | 62% / 2.4 | 32% / 3.3 | 13% / 3.7 | 29% / 3.4 | 59% / 2.7 | 39% / 3.2 |
| Difícil (6 PA): 4 Veteranos | 50% / 2.9 | 66% / 2.4 | 47% / 2.9 | 71% / 2.3 | 89% / 1.6 | 79% / 2.0 |
| Difícil (6 PA): 2 Elites + 2 Comuns | 7% / 3.9 | 12% / 3.8 | 4% / 3.9 | 8% / 3.9 | 24% / 3.6 | 12% / 3.8 |
| Difícil (6 PA): Chefe + 2 Comuns | 72% / 2.2 | 62% / 2.6 | 45% / 3.0 | 58% / 2.7 | 58% / 2.7 | 48% / 2.9 |
| Extrema (7 PA): 7 Comuns | 35% / 3.2 | 7% / 3.9 | 1% / 4.0 | 3% / 4.0 | 15% / 3.8 | 4% / 3.9 |
| Extrema (7 PA): 3 Elites + 1 Comum | 2% / 4.0 | 4% / 3.9 | 1% / 4.0 | 2% / 4.0 | 8% / 3.9 | 2% / 4.0 |
| Extrema (7 PA): Chefe + 3 Comuns | 36% / 3.2 | 23% / 3.6 | 10% / 3.8 | 14% / 3.7 | 17% / 3.7 | 9% / 3.8 |

## 5. Peso do Vigor (taijutsu contra o padrão do nível)

| Vigor | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| d4 | 30% | 27% | 29% | 16% | 14% | 14% |
| d6 | 40% | 39% | 39% | 25% | 24% | 25% |
| d8 | 50% | 50% | 49% | 40% | 36% | 37% |
| d10 | 59% | 60% | 61% | 49% | 51% | 52% |
| d12 | 68% | 70% | 71% | 61% | 62% | 61% |
