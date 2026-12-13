# Resultados do simulador

Gerado por `python regras/simulador.py 3000`. 3000 lutas por célula. Modelo simplificado (sem posição nem controle): vale para comparar, não para prever.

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
| taijutsu | 51% | 68% | 62% | 49% | 4.7 |
| kenjutsu | 32% | 52% | 45% | 33% | 4.6 |
| bukijutsu | 39% | 56% | 50% | 39% | 4.9 |
| ninjutsu | 51% | 67% | 61% | 48% | 4.8 |

### Nível 17

| | taijutsu | kenjutsu | bukijutsu | ninjutsu | rodadas |
|---|---|---|---|---|---|
| taijutsu | 50% | 57% | 60% | 40% | 4.8 |
| kenjutsu | 44% | 50% | 53% | 35% | 4.9 |
| bukijutsu | 41% | 45% | 49% | 32% | 5.0 |
| ninjutsu | 61% | 65% | 68% | 50% | 5.8 |

### Nível 20

| | taijutsu | kenjutsu | bukijutsu | ninjutsu | rodadas |
|---|---|---|---|---|---|
| taijutsu | 49% | 67% | 61% | 68% | 5.1 |
| kenjutsu | 33% | 51% | 44% | 52% | 5.0 |
| bukijutsu | 40% | 58% | 50% | 60% | 5.4 |
| ninjutsu | 32% | 49% | 40% | 49% | 6.1 |

## 2. Modos: um usuário contra um rival igual sem modo

| Modo | Nível | Vitória | Rodadas |
|---|---|---|---|
| Marca I | 5 | 83% | 3.4 |
| Marca II | 9 | 87% | 2.9 |
| Sábio imperfeito | 9 | 68% | 4.2 |
| Sábio perfeito | 13 | 74% | 5.3 |
| Bijū Nível 1 | 9 | 97% | 2.9 |
| Bijū II Básico | 13 | 95% | 4.1 |
| Bijū II Avançado | 13 | 98% | 3.7 |
| Bijū Nível 3 | 17 | 98% | 3.6 |
| Byakugō | 9 | 79% | 3.2 |
| Portão 1 | 5 | 82% | 3.4 |
| Portão 2 | 5 | 81% | 3.5 |
| Portão 3 | 9 | 73% | 2.9 |
| Portão 4 | 9 | 91% | 2.6 |
| Portão 5 | 13 | 93% | 3.3 |
| Portão 6 | 17 | 92% | 2.9 |
| Portão 7 | 20 | 89% | 3.1 |
| Portão 8 | 20 | 97% | 2.2 |

## 3. Um usuário de modo contra uma dupla do mesmo nível

| Modo | Nível | Vitória |
|---|---|---|
| Marca I | 5 | 17% |
| Marca II | 9 | 19% |
| Sábio imperfeito | 9 | 29% |
| Sábio perfeito | 13 | 24% |
| Bijū Nível 1 | 9 | 56% |
| Bijū II Básico | 13 | 33% |
| Bijū II Avançado | 13 | 44% |
| Bijū Nível 3 | 17 | 34% |
| Byakugō | 9 | 13% |
| Portão 1 | 5 | 16% |
| Portão 2 | 5 | 16% |
| Portão 3 | 9 | 10% |
| Portão 4 | 9 | 31% |
| Portão 5 | 13 | 24% |
| Portão 6 | 17 | 14% |
| Portão 7 | 20 | 8% |
| Portão 8 | 20 | 27% |

## 4. Grupo de 4 contra os encontros do Livro IV

Vitória do grupo / média de personagens caídos.

| Encontro | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| Normal (4 PA): 8 Soldados | 58% / 2.5 | 97% / 0.9 | 38% / 3.1 | 70% / 2.3 | 92% / 1.5 | 79% / 1.9 |
| Normal (4 PA): 4 Comuns | 99% / 0.6 | 97% / 0.9 | 93% / 1.2 | 99% / 0.7 | 100% / 0.4 | 100% / 0.5 |
| Normal (4 PA): 2 Elites | 73% / 2.0 | 87% / 1.5 | 81% / 1.7 | 94% / 1.2 | 99% / 0.7 | 97% / 0.9 |
| Normal (4 PA): 1 Chefe | 92% / 1.3 | 94% / 1.1 | 90% / 1.3 | 95% / 1.1 | 97% / 0.9 | 93% / 1.2 |
| Difícil (5 PA): 5 Comuns | 87% / 1.5 | 73% / 2.2 | 53% / 2.7 | 77% / 2.1 | 94% / 1.3 | 85% / 1.7 |
| Difícil (5 PA): 2 Elites + 1 Comum | 32% / 3.3 | 48% / 2.9 | 29% / 3.3 | 48% / 2.9 | 76% / 2.2 | 60% / 2.6 |
| Difícil (5 PA): Chefe + 1 Comum | 71% / 2.3 | 70% / 2.3 | 55% / 2.7 | 68% / 2.4 | 67% / 2.4 | 56% / 2.7 |
| Extrema (6 PA): 6 Comuns | 60% / 2.5 | 34% / 3.3 | 14% / 3.7 | 29% / 3.5 | 61% / 2.7 | 34% / 3.3 |
| Extrema (6 PA): 4 Veteranos | 48% / 2.9 | 66% / 2.4 | 48% / 2.9 | 70% / 2.4 | 89% / 1.7 | 80% / 2.0 |
| Extrema (6 PA): 3 Elites | 15% / 3.7 | 28% / 3.4 | 15% / 3.7 | 26% / 3.5 | 51% / 2.9 | 35% / 3.3 |
| Extrema (6 PA): Chefe + 2 Comuns | 29% / 3.4 | 29% / 3.4 | 15% / 3.7 | 16% / 3.7 | 18% / 3.7 | 10% / 3.8 |

## 5. Peso do Vigor (taijutsu contra o padrão do nível)

| Vigor | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| d4 | 30% | 30% | 28% | 12% | 11% | 9% |
| d6 | 40% | 44% | 47% | 28% | 28% | 26% |
| d8 | 50% | 50% | 50% | 30% | 27% | 28% |
| d10 | 61% | 65% | 70% | 49% | 50% | 48% |
| d12 | 68% | 70% | 73% | 52% | 52% | 52% |
