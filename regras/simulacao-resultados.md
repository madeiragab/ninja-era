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
| Bijū II Avançado | 13 | 94% | 3.4 |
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
| Bijū Nível 1 (cooperação) | 9 | 93% | 2.9 |
| Bijū II Básico (cooperação) | 13 | 93% | 3.7 |
| Bijū II Avançado (cooperação) | 13 | 95% | 3.4 |
| Bijū Nível 3 (cooperação) | 17 | 95% | 3.2 |

## 3. Um usuário de modo contra uma dupla do mesmo nível

| Modo | Nível | Vitória |
|---|---|---|
| Marca I | 5 | 16% |
| Marca II | 9 | 18% |
| Sábio imperfeito | 9 | 28% |
| Sábio perfeito | 13 | 24% |
| Bijū Nível 1 | 9 | 41% |
| Bijū II Básico | 13 | 29% |
| Bijū II Avançado | 13 | 29% |
| Bijū Nível 3 | 17 | 26% |
| Byakugō | 9 | 13% |
| Portão 1 | 5 | 16% |
| Portão 2 | 5 | 15% |
| Portão 3 | 9 | 10% |
| Portão 4 | 9 | 32% |
| Portão 5 | 13 | 25% |
| Portão 6 | 17 | 21% |
| Portão 7 | 20 | 16% |
| Portão 8 | 20 | 30% |
| Bijū Nível 1 (cooperação) | 9 | 40% |
| Bijū II Básico (cooperação) | 13 | 31% |
| Bijū II Avançado (cooperação) | 13 | 36% |
| Bijū Nível 3 (cooperação) | 17 | 30% |

## 4. Grupo de 4 contra os encontros do Livro IV

Vitória do grupo / média de personagens caídos.

| Encontro | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| Normal (4 PA): 8 Soldados | 98% / 0.5 | 98% / 0.9 | 96% / 0.7 | 100% / 0.4 | 100% / 0.2 | 100% / 0.2 |
| Normal (4 PA): 4 Comuns | 98% / 0.6 | 97% / 0.9 | 92% / 1.2 | 99% / 0.7 | 100% / 0.4 | 99% / 0.5 |
| Normal (4 PA): 1 Elite + 1 Comum + 1 Soldado | 88% / 1.4 | 93% / 1.2 | 84% / 1.6 | 97% / 1.0 | 99% / 0.7 | 99% / 0.7 |
| Normal (4 PA): 1 Chefe | 92% / 1.3 | 95% / 1.1 | 90% / 1.3 | 95% / 1.1 | 97% / 0.9 | 94% / 1.2 |
| Difícil (5 PA): 5 Comuns | 87% / 1.5 | 73% / 2.2 | 54% / 2.7 | 78% / 2.0 | 93% / 1.3 | 85% / 1.7 |
| Difícil (5 PA): 2 Elites | 72% / 2.1 | 89% / 1.5 | 81% / 1.7 | 94% / 1.1 | 99% / 0.7 | 97% / 0.9 |
| Difícil (5 PA): Chefe + 1 Comum | 71% / 2.3 | 70% / 2.3 | 56% / 2.7 | 68% / 2.4 | 66% / 2.4 | 58% / 2.6 |
| Extrema (6 PA): 6 Comuns | 60% / 2.5 | 34% / 3.3 | 15% / 3.7 | 28% / 3.4 | 61% / 2.7 | 38% / 3.2 |
| Extrema (6 PA): 4 Veteranos | 49% / 2.9 | 67% / 2.4 | 46% / 2.9 | 73% / 2.3 | 89% / 1.6 | 78% / 2.0 |
| Extrema (6 PA): 2 Elites + 1 Comum | 32% / 3.3 | 48% / 2.9 | 31% / 3.3 | 50% / 2.9 | 75% / 2.2 | 60% / 2.6 |
| Extrema (6 PA): Chefe + 2 Comuns | 74% / 2.2 | 63% / 2.5 | 47% / 3.0 | 59% / 2.7 | 59% / 2.7 | 49% / 2.9 |

## 5. Peso do Vigor (taijutsu contra o padrão do nível)

| Vigor | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| d4 | 31% | 28% | 27% | 18% | 14% | 13% |
| d6 | 40% | 40% | 38% | 27% | 23% | 24% |
| d8 | 49% | 50% | 50% | 37% | 38% | 36% |
| d10 | 61% | 60% | 62% | 51% | 50% | 50% |
| d12 | 69% | 70% | 72% | 61% | 60% | 60% |
