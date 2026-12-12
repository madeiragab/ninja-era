#!/bin/bash
# tenta as capas novas e depois o lote pendente, de 10 em 10 min, até o limite do Codex liberar
cd "$(dirname "$0")/.."
G=regras/gerar-arte.sh
for i in $(seq 1 60); do
  $G livro5 capa contra "a whole ninja village drawn in sprawling black ink: layered tiled rooftops, a central tower, wooden bridges and lanterns, stone walls and mountains behind, seen from a high angle, no people, no faces, no text"
  $G extra capa contra "a cursed seal mark: a ring of three comma-shaped dots at the centre, from which jagged flame-like black tendrils spread outward and crawl across the page like cracks, bold dry-brush ink, symmetrical centre, no body, no faces"
  [ -f imagens/livro5/capa.png ] && [ -f imagens/extra/capa.png ] && break
  sleep 600
done
bash regras/lote-arte.sh
