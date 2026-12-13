<div align="center">

# Ninja Era

**RPG de mesa de fã no mundo ninja**<br>
Dados que sobem de passo (d4 a d12), chakra que cresce na luta e um preço real para quem força além do limite.

[**▶ Começar a ler**](https://madeiragab.github.io/ninja-era/manual-do-ninja.html) · [Todos os livros](https://madeiragab.github.io/ninja-era/) · [Simulações](regras/simulacao-resultados.md)

<img src="imagens/capa.webp" width="240" alt="Capa do Manual do Ninja">
<img src="imagens/livro2/capa.webp" width="240" alt="Capa de Jutsus e Kekkei Genkai">
<img src="imagens/extra/capa.webp" width="240" alt="Capa do Livro Extra">

</div>

> [!NOTE]
> **Este sistema foi vibecodado.** Regras, textos, páginas, scripts e o simulador foram feitos conversando com uma IA (Claude), e as artes foram geradas por IA. A direção, as ideias e a palavra final são humanas. Ele ainda não passou por teste de mesa: se algo quebrar na sua campanha, abra uma [issue](https://github.com/madeiragab/ninja-era/issues).

## Os livros

| | Livro | O que tem |
|---|---|---|
| I | [Manual do Ninja](https://madeiragab.github.io/ninja-era/manual-do-ninja.html) | Regras básicas, chakra, combate, elementos, patentes, itens e comida |
| II | [Jutsus e Kekkei Genkai](https://madeiragab.github.io/ninja-era/livro-de-jutsus.html) | 1.375 jutsus, manobras, clãs, evolução de linhagens, transplante de dōjutsu, Byakugō e criação de jutsus |
| III | [Arsenal e Equipamento](https://madeiragab.github.io/ninja-era/livro-arsenal.html) | Armas, armaduras, melhorias, selos, marionetes, ryō e relíquias |
| IV | [Inimigos, Aliados e Desafios](https://madeiragab.github.io/ninja-era/livro-inimigos.html) | NPCs, encontros, hordas, chefes, perigos e minigames |
| V | [Manual do Mestre](https://madeiragab.github.io/ninja-era/livro-mestre.html) | Como mestrar, criar o mundo, NPCs e chefes com poderes, missões, campanha solo e aventura pronta |
| Extra | [Livro Extra](https://madeiragab.github.io/ninja-era/livro-extra.html) | Senjutsu, Marca da Maldição, Bijū e Jinchūriki, invocações, Oito Portões |

## Para jogar

1. Junte d4, d6, d8, d10 e d12.
2. Cada jogador cria um Genin pelo capítulo quatro do [Manual](https://madeiragab.github.io/ninja-era/manual-do-ninja.html).
3. Quem mestra lê o Livro V e monta os encontros pelo Livro IV.

## Balanceamento

O simulador roda milhares de lutas entre estilos, transformações e grupos contra inimigos:

```
python regras/simulador.py 3000 > regras/simulacao-resultados.md
```

Ele ignora posição, área e controle. O [simulador tático](regras/simulador_tatico.py) inclui os três ([resultados](regras/simulacao-tatica-resultados.md)): com trabalho em equipe, o grupo vence bem mais. Os dois servem para comparar construções, não para prever uma sessão. O que ele mostra hoje:

- Os quatro estilos (taijutsu, kenjutsu, bukijutsu e ninjutsu) vencem uns aos outros entre 32% e 68% das vezes.
- Uma transformação ganha do rival igual na maioria das vezes e perde para dois.
- Em campanha solo, com 1 a 3 NPCs de party, o grupo vence cerca de 9 em 10 encontros Normais.
- Versão congelada para jogar: [v1.0](https://github.com/madeiragab/ninja-era/releases/tag/v1.0).
- Cerca de 4 em cada 10 turnos não causam dano: errar, ser esquivado ou gastar o turno chegando perto faz parte.
- Encontros "Normais" costumam ser vencidos; os "Extremos" derrubam o grupo com frequência.

As decisões de design ficam em [`regras/decisoes.md`](regras/decisoes.md).

---

<sub>Projeto de fã, sem fins lucrativos. *Naruto* e os elementos próprios dessa franquia pertencem a Masashi Kishimoto e aos seus titulares e licenciados, incluindo Shueisha e Studio Pierrot. Este projeto não é afiliado, aprovado ou patrocinado por eles.</sub>
