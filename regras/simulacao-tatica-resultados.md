# Resultados do simulador tático

Gerado por `python regras/simulador_tatico.py 1200`. Posição, área e controle ligados. 1200 lutas por célula. Selamento, invocações, clones, cura, terreno e elementos ficam de fora.

## 1. Duelos (vitória da linha, média dos seis níveis)

### Começando perto

| | taijutsu | kenjutsu | bukijutsu | ninjutsu | genjutsu |
|---|---|---|---|---|---|
| taijutsu | 50% | 61% | 57% | 57% | 82% |
| kenjutsu | 38% | 49% | 42% | 47% | 73% |
| bukijutsu | 43% | 58% | 51% | 51% | 85% |
| ninjutsu | 42% | 53% | 47% | 51% | 92% |
| genjutsu | 18% | 26% | 15% | 9% | 50% |

### Começando longe

| | taijutsu | kenjutsu | bukijutsu | ninjutsu | genjutsu |
|---|---|---|---|---|---|
| taijutsu | 49% | 63% | 56% | 59% | 81% |
| kenjutsu | 35% | 51% | 45% | 48% | 74% |
| bukijutsu | 45% | 58% | 49% | 52% | 85% |
| ninjutsu | 42% | 53% | 49% | 49% | 90% |
| genjutsu | 19% | 26% | 13% | 9% | 48% |

## 2. O que cada regra muda (grupo padrão de 4)

### Contra 8 Soldados: vitória / caídos

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| nada | 3% / 3.9 | 50% / 2.8 | 32% / 3.3 | 55% / 2.7 | 95% / 1.2 | 68% / 2.3 |
| só posição | 7% / 3.9 | 61% / 2.3 | 46% / 2.9 | 68% / 2.2 | 96% / 0.8 | 78% / 1.8 |
| + área | 8% / 3.8 | 75% / 1.8 | 70% / 2.0 | 88% / 1.3 | 99% / 0.5 | 91% / 1.1 |
| + controle | 8% / 3.8 | 77% / 1.7 | 72% / 1.9 | 88% / 1.3 | 99% / 0.5 | 91% / 1.1 |

### Contra 6 Comuns: vitória / caídos

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| nada | 9% / 3.8 | 2% / 4.0 | 1% / 4.0 | 2% / 4.0 | 9% / 3.8 | 2% / 4.0 |
| só posição | 14% / 3.7 | 6% / 3.9 | 2% / 4.0 | 6% / 3.9 | 22% / 3.5 | 9% / 3.8 |
| + área | 16% / 3.6 | 12% / 3.7 | 10% / 3.8 | 18% / 3.6 | 37% / 3.0 | 21% / 3.5 |
| + controle | 16% / 3.6 | 12% / 3.7 | 9% / 3.8 | 20% / 3.5 | 43% / 2.9 | 29% / 3.3 |

### Contra 1 Chefe: vitória / caídos

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| nada | 100% / 0.6 | 100% / 0.4 | 100% / 0.4 | 100% / 0.3 | 100% / 0.2 | 100% / 0.3 |
| só posição | 96% / 0.9 | 99% / 0.6 | 96% / 0.8 | 99% / 0.5 | 100% / 0.4 | 99% / 0.5 |
| + área | 96% / 0.9 | 98% / 0.6 | 96% / 0.7 | 99% / 0.5 | 100% / 0.4 | 99% / 0.5 |
| + controle | 96% / 0.9 | 99% / 0.6 | 97% / 0.7 | 99% / 0.5 | 100% / 0.4 | 99% / 0.6 |

## 3. Quantos controladores no grupo

### Contra 1 Chefe

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| nenhum | 96% | 98% | 98% | 99% | 100% | 98% |
| 1 | 98% | 99% | 99% | 100% | 100% | 100% |
| 2 | 98% | 100% | 99% | 100% | 100% | 100% |
| 4 | 96% | 99% | 98% | 100% | 100% | 99% |

### Contra 3 Elites

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| nenhum | 3% | 17% | 14% | 23% | 44% | 33% |
| 1 | 5% | 21% | 14% | 31% | 58% | 37% |
| 2 | 5% | 14% | 10% | 42% | 56% | 47% |
| 4 | 1% | 5% | 2% | 23% | 48% | 16% |

### 1 Chefe, com 2 controladores, sem a proteção contra controle forte

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| com proteção | 97% | 100% | 99% | 100% | 100% | 100% |
| sem proteção | 100% | 100% | 100% | 100% | 100% | 100% |

## 4. Encontros do Livro IV (grupo padrão)

### Vitória / caídos

| | Nv 1 | Nv 5 | Nv 9 | Nv 13 | Nv 17 | Nv 20 |
|---|---|---|---|---|---|---|
| Normal (4 PA): 8 Soldados | 88% / 1.3 | 76% / 1.8 | 70% / 2.0 | 89% / 1.3 | 99% / 0.5 | 92% / 1.1 |
| Normal (4 PA): 4 Comuns | 89% / 1.3 | 89% / 1.3 | 87% / 1.4 | 97% / 0.9 | 99% / 0.5 | 98% / 0.6 |
| Normal (4 PA): 1 Elite + 1 Comum + 1 Soldado | 76% / 1.9 | 91% / 1.2 | 87% / 1.4 | 96% / 1.0 | 99% / 0.5 | 98% / 0.7 |
| Normal (4 PA): 1 Chefe | 96% / 0.9 | 99% / 0.6 | 97% / 0.7 | 100% / 0.5 | 100% / 0.4 | 98% / 0.6 |
| Difícil (5 PA): 5 Comuns | 48% / 2.8 | 44% / 2.9 | 40% / 3.0 | 62% / 2.4 | 83% / 1.6 | 70% / 2.0 |
| Difícil (5 PA): 2 Elites | 63% / 2.3 | 87% / 1.4 | 84% / 1.5 | 96% / 0.9 | 98% / 0.6 | 98% / 0.8 |
| Difícil (5 PA): Chefe + 1 Comum | 64% / 2.4 | 72% / 2.1 | 65% / 2.3 | 75% / 2.0 | 74% / 2.0 | 69% / 2.2 |
| Extrema (6 PA): 6 Comuns | 13% / 3.7 | 15% / 3.6 | 10% / 3.8 | 21% / 3.5 | 46% / 2.8 | 26% / 3.4 |
| Extrema (6 PA): 4 Veteranos | 24% / 3.4 | 56% / 2.5 | 46% / 2.8 | 66% / 2.2 | 84% / 1.6 | 73% / 2.0 |
| Extrema (6 PA): 2 Elites + 1 Comum | 15% / 3.7 | 34% / 3.2 | 29% / 3.3 | 45% / 2.9 | 67% / 2.3 | 55% / 2.6 |
| Extrema (6 PA): Chefe + 2 Comuns | 54% / 2.7 | 60% / 2.5 | 53% / 2.6 | 63% / 2.5 | 66% / 2.3 | 57% / 2.6 |

## 5. Modos contra uma dupla (taijutsu + ninjutsu)

### Vitória do usuário

| | Vitória |
|---|---|
| Marca I | 9% |
| Marca II | 9% |
| Sábio imperfeito | 19% |
| Sábio perfeito | 12% |
| Bijū Nível 1 | 33% |
| Bijū II Básico | 12% |
| Bijū II Avançado | 6% |
| Bijū Nível 3 | 5% |
| Byakugō | 11% |
| Portão 1 | 7% |
| Portão 2 | 8% |
| Portão 3 | 8% |
| Portão 4 | 21% |
| Portão 5 | 10% |
| Portão 6 | 5% |
| Portão 7 | 6% |
| Portão 8 | 9% |
| Bijū Nível 1 (cooperação) | 39% |
| Bijū II Básico (cooperação) | 16% |
| Bijū II Avançado (cooperação) | 20% |
| Bijū Nível 3 (cooperação) | 19% |

## 6. Campanha solo: protagonista (taijutsu) com NPCs de party completos

Vitória do grupo / protagonista caído, média dos seis níveis. Inimigos: Comuns (e um Soldado nas metades).

### Vitória / protagonista caído

| | Normal | Difícil | Extrema |
|---|---|---|---|
| sozinho | 87% / 13% | 86% / 14% | 43% / 57% |
| 1 NPC | 93% / 12% | 59% / 47% | 35% / 71% |
| 2 NPC | 94% / 20% | 72% / 46% | 19% / 87% |
| 3 NPC | 93% / 34% | 59% / 67% | 21% / 89% |

## 7. Erros e turnos sem dano

Turno sem dano: errou, o alvo esquivou, aparou tudo ou se substituiu, estava atordoado, fora de alcance ou usou controle.

| Estilo | Turnos sem dano | Lutas com 3 ou mais turnos secos seguidos |
|---|---|---|
| taijutsu | 38% | 10% |
| kenjutsu | 37% | 9% |
| bukijutsu | 44% | 21% |
| ninjutsu | 43% | 20% |
| genjutsu | 74% | 88% |

