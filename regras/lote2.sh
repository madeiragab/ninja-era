#!/bin/bash
cd "$(dirname "$0")/.."
G=regras/gerar-arte.sh
( $G livro5 contracapa contra "a hooded game-master ninja seen from behind sitting alone on a cliff edge above a vast valley of rooftops and rivers, a rolled map and a lantern beside, long scarf in the wind"
  $G extra contracapa contra "a single hooded ninja seen from behind standing before a huge empty torii gate, curling black tendrils of ink creeping across the ground toward the feet" ) &
( $G livro5 capa contra "a whole ninja village drawn in sprawling black ink: layered tiled rooftops, a central tower, wooden bridges and lanterns, stone walls and mountains behind, seen from a high angle, no people, no faces, no text"
  $G extra capa contra "a cursed seal mark: a ring of three comma-shaped dots at the centre, from which jagged flame-like black tendrils spread outward and crawl across the page like cracks, bold dry-brush ink, symmetrical centre, no body, no faces" ) &
bash regras/lote-arte.sh &
wait
