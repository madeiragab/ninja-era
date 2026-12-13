# Resultados do simulador tático

Gerado por `python regras/simulador_tatico.py 1200`. Posição, área e controle ligados. 1200 lutas por célula. Selamento, invocações, clones, cura, terreno e elementos ficam de fora.

## 1. Duelos (vitória da linha, média dos seis níveis)

### Começando perto

| | taijutsu | kenjutsu | bukijutsu | ninjutsu | genjutsu |
|---|---|---|---|---|---|
| taijutsu | 51% | 64% | 57% | 54% | 88% |
| kenjutsu | 36% | 52% | 45% | 44% | 81% |
| bukijutsu | 44% | 53% | 48% | 49% | 89% |
| ninjutsu | 46% | 58% | 51% | 49% | 91% |
| genjutsu | 13% | 19% | 10% | 10% | 47% |

### Começando longe

| | taijutsu | kenjutsu | bukijutsu | ninjutsu | genjutsu |
|---|---|---|---|---|---|
| taijutsu | 51% | 61% | 56% | 53% | 89% |
| kenjutsu | 37% | 50% | 47% | 44% | 83% |
| bukijutsu | 42% | 56% | 52% | 50% | 88% |
| ninjutsu | 46% | 59% | 51% | 50% | 91% |
| genjutsu | 12% | 17% | 10% | 9% | 50% |

## 2. O que cada regra muda (grupo padrão de 4)

### Contra 8 Soldados: vitória / caídos

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| nada | 73% / 2.8 | 99% / 1.0 | 99% / 0.9 | 100% / 0.6 | 100% / 0.2 | 100% / 0.3 |
| só posição | 68% / 2.8 | 99% / 0.8 | 97% / 0.9 | 100% / 0.3 | 100% / 0.1 | 100% / 0.3 |
| + área | 68% / 2.8 | 100% / 0.6 | 99% / 0.6 | 100% / 0.2 | 100% / 0.1 | 100% / 0.2 |
| + controle | 64% / 2.9 | 99% / 0.6 | 99% / 0.6 | 100% / 0.2 | 100% / 0.1 | 100% / 0.1 |

### Contra 6 Comuns: vitória / caídos

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| nada | 79% / 2.4 | 63% / 3.3 | 45% / 3.9 | 84% / 2.6 | 99% / 1.5 | 92% / 2.0 |
| só posição | 76% / 2.4 | 64% / 3.1 | 46% / 3.6 | 81% / 2.4 | 96% / 1.3 | 85% / 2.0 |
| + área | 76% / 2.5 | 66% / 2.9 | 54% / 3.3 | 84% / 2.1 | 97% / 1.2 | 87% / 1.8 |
| + controle | 77% / 2.3 | 69% / 2.6 | 59% / 2.9 | 92% / 1.5 | 98% / 0.9 | 91% / 1.3 |

### Contra 1 Chefe: vitória / caídos

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| nada | 100% / 0.7 | 100% / 0.4 | 100% / 0.6 | 100% / 0.5 | 100% / 0.3 | 100% / 0.4 |
| só posição | 99% / 0.8 | 100% / 0.6 | 99% / 0.9 | 100% / 0.5 | 100% / 0.5 | 100% / 0.6 |
| + área | 99% / 0.8 | 100% / 0.7 | 98% / 0.9 | 100% / 0.5 | 100% / 0.5 | 100% / 0.6 |
| + controle | 100% / 0.4 | 100% / 0.4 | 100% / 0.4 | 100% / 0.3 | 100% / 0.2 | 100% / 0.3 |

## 3. Quantos controladores no grupo

### Contra 1 Chefe

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| nenhum | 95% | 97% | 92% | 96% | 98% | 94% |
| 1 | 96% | 98% | 97% | 98% | 100% | 99% |
| 2 | 93% | 96% | 93% | 100% | 100% | 99% |
| 4 | 87% | 95% | 87% | 98% | 99% | 96% |

### Contra 3 Elites

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| nenhum | 7% | 26% | 18% | 33% | 60% | 43% |
| 1 | 8% | 26% | 15% | 48% | 65% | 44% |
| 2 | 6% | 13% | 12% | 45% | 62% | 51% |
| 4 | 2% | 5% | 1% | 20% | 57% | 14% |

### 1 Chefe, com 2 controladores, sem a proteção contra controle forte

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| com proteção | 95% | 97% | 93% | 100% | 100% | 98% |
| sem proteção | 100% | 100% | 100% | 100% | 100% | 100% |

## 4. Encontros do Livro IV (grupo padrão)

### Vitória / caídos

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| Normal (4 PA): 8 Soldados | 100% / 0.4 | 98% / 0.6 | 99% / 0.5 | 100% / 0.2 | 100% / 0.1 | 100% / 0.1 |
| Normal (4 PA): 4 Comuns | 100% / 0.3 | 100% / 0.3 | 100% / 0.3 | 100% / 0.1 | 100% / 0.0 | 100% / 0.1 |
| Normal (4 PA): 2 Elites | 96% / 1.0 | 100% / 0.4 | 100% / 0.5 | 100% / 0.2 | 100% / 0.1 | 100% / 0.1 |
| Normal (4 PA): 1 Chefe | 100% / 0.4 | 100% / 0.3 | 100% / 0.4 | 100% / 0.3 | 100% / 0.2 | 100% / 0.2 |
| Difícil (6 PA): 6 Comuns | 78% / 2.2 | 67% / 2.7 | 61% / 2.8 | 91% / 1.6 | 98% / 0.9 | 91% / 1.4 |
| Difícil (6 PA): 4 Veteranos | 84% / 2.0 | 97% / 1.0 | 91% / 1.4 | 100% / 0.6 | 100% / 0.3 | 100% / 0.4 |
| Difícil (6 PA): 2 Elites + 2 Comuns | 33% / 4.0 | 67% / 2.8 | 57% / 3.1 | 83% / 2.0 | 96% / 1.2 | 90% / 1.5 |
| Difícil (6 PA): Chefe + 2 Comuns | 97% / 1.0 | 98% / 1.1 | 96% / 1.1 | 98% / 0.8 | 100% / 0.8 | 99% / 0.8 |
| Extrema (7 PA): 7 Comuns | 47% / 3.6 | 32% / 4.0 | 22% / 4.3 | 52% / 3.4 | 76% / 2.3 | 58% / 3.0 |
| Extrema (7 PA): 3 Elites + 1 Comum | 10% / 4.7 | 33% / 4.0 | 21% / 4.3 | 48% / 3.5 | 75% / 2.4 | 59% / 3.0 |
| Extrema (7 PA): Chefe + 3 Comuns | 79% / 2.3 | 81% / 2.2 | 76% / 2.4 | 83% / 2.1 | 91% / 1.7 | 85% / 1.9 |

## 5. Modos contra uma dupla (taijutsu + ninjutsu)

### Vitória do usuário

| | Vitória |
|---|---|
| Marca I | 10% |
| Marca II | 21% |
| Sábio imperfeito | 28% |
| Sábio perfeito | 16% |
| Bijū Nível 1 | 46% |
| Bijū II Básico | 22% |
| Bijū II Avançado | 26% |
| Bijū Nível 3 | 28% |
| Byakugō | 18% |
| Portão 1 | 9% |
| Portão 2 | 10% |
| Portão 3 | 12% |
| Portão 4 | 34% |
| Portão 5 | 18% |
| Portão 6 | 15% |
| Portão 7 | 17% |
| Portão 8 | 33% |

