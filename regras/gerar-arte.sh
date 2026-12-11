#!/bin/bash
# gera uma imagem com o Codex: gerar-arte.sh pasta nome tipo "assunto"   (tipo: fig = aquarela de tinta em bege; contra = tinta preta, fundo liso)
cd "$(dirname "$0")/.."
if [ "$3" = "fig" ]; then
STYLE="Style: traditional Japanese sumi-e ink wash illustration, bold expressive black brush strokes, soft blue-grey washes, deep indigo as the main accent with small touches of gold, on a plain flat warm beige paper background (hex #efe2c4) that fills the whole frame with no border and no vignette. Landscape orientation 3:2, 1536x1024. Fully original design: do NOT depict any existing anime or manga character, symbol or village emblem. No text, no letters, no signature, no watermark."
else
STYLE="Style: traditional Japanese sumi-e black ink brush painting, pure black ink only (no colour, no grey wash), bold confident brushstrokes with dry-brush streaks and ink splashes. Vertical portrait 2:3, 1024x1536. All people are fully covered by hoods and masks and shown from behind or in deep profile so NO faces or eyes are visible. Background: perfectly flat uniform light off-white #ece6d8, no paper texture, no shadows, no frame, no text, no seals, no signature. Fully original: no existing anime or manga character or emblem."
fi
[ -f "imagens/$1/$2.png" ] && exit 0
echo "Use your image generation tool to create ONE image. Subject: $4. $STYLE Then copy the generated PNG to ./imagens/$1/$2.png. Reply only with the final path." | codex exec --skip-git-repo-check -C "$PWD" --sandbox workspace-write - > "imagens/$1/$2.log" 2>&1
