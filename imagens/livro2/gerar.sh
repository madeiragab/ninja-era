#!/bin/bash
# gera uma imagem com o Codex: gerar.sh nome "assunto" formato
cd "$(dirname "$0")/../.."
STYLE="Style: traditional Japanese sumi-e ink wash illustration, bold expressive black brush strokes, soft blue-grey washes, deep indigo as the main accent with small touches of gold, on a plain flat warm beige paper background (hex #efe2c4) that fills the whole frame with no border and no vignette. Fully original design: do NOT depict any existing anime or manga character, symbol or village emblem. No text, no letters, no signature, no watermark."
codex exec --skip-git-repo-check -C "$PWD" --sandbox workspace-write "Use your image generation tool to create ONE image. Subject: $2. $STYLE $3 Then copy the generated PNG to ./imagens/livro2/$1.png. Reply only with the final path." > imagens/livro2/$1.log 2>&1
