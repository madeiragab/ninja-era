#!/bin/bash
cd "$(dirname "$0")/.."
G=regras/gerar-arte.sh
( $G livro1 contracapa contra "a lone hooded ninja seen from behind climbing a long stone stairway toward a distant village on a hill at dawn, long scarf flowing"
  $G livro3 contracapa contra "a hooded ninja seen from behind kneeling beside spread-out gear: an unrolled scroll, open pouches, bandage rolls, rope and a tool belt, cloth trailing"
  $G livro4 contracapa contra "four hooded ninja standing back to back in a circle facing outward, an enormous coiling serpent-like beast looming above them as a shadow, cloth flowing" ) &
( $G livro3 inventario fig "a ninja's open backpack with scrolls, pouches, rope, bandages and a tool belt spread on the ground beside a kneeling hooded ninja seen from behind"
  $G livro3 armas fig "a wooden weapon rack holding swords in sheaths, a spear, a kusarigama chain and throwing stars laid on a cloth"
  $G livro3 armaduras fig "a light armor vest and arm guards on a wooden stand, a ninja hand adjusting a strap, seen from behind"
  $G livro3 marionetes fig "a hooded ninja seen from behind controlling a wooden puppet with glowing chakra threads, the puppet has a small open compartment" ) &
( $G livro4 npcs fig "a crowd of shadowy hooded soldiers in loose formation facing one lone ninja across an open field"
  $G livro4 chefes fig "a giant masked beast shown in three overlapping forms, each larger than the last, with a small group of ninja below"
  $G livro4 aliados fig "four ninja seated around a small campfire studying a map, seen from behind and in profile"
  $G livro4 perigos fig "a ninja leaping across a collapsing rope bridge over a deep gorge while paper tags explode"
  $G livro4 minigames fig "two ninja kneeling at a low table across a board of scrolls and small tokens with an hourglass, seen from above" ) &
wait
echo fim > /tmp/lote-arte.done
