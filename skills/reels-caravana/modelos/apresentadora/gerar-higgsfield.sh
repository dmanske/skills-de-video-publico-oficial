#!/bin/zsh
# uso: gerar.sh <nome>  — gera um vídeo na Higgsfield (Wan 3.0, 1080p, 9:16)
cd "${0:A:h}"
n=$1; id(){ grep "^$1 " ids.txt | awk '{print $2}'; }
FALA="The woman from the reference image talks directly to the camera like a TV presenter, lip-synced exactly to the reference audio (Brazilian Portuguese). Keep her appearance identical to the reference: same face, long wavy dark hair, red jersey, holding the microphone near her chest. Natural friendly presenter delivery, mouth moving clearly with each word, subtle head movements and expressions, a small natural hand gesture. Static camera, same framing and same background as the reference image, realistic, no text."
case $n in
  v1-maracana) args=(--image $(id i1-maracana.jpg) --audio $(id a1-maracana.mp3) --duration 2 --prompt "$FALA");;
  v2-frente)   args=(--image $(id i2-frente.jpg) --audio $(id a2-frente.mp3) --duration 4 --prompt "$FALA");;
  v3-porta)    args=(--image $(id i3-porta.jpg) --audio $(id a3-porta.mp3) --duration 3 --prompt "$FALA She gestures with her free hand inviting toward the open bus door.");;
  v4-mapa)     args=(--image $(id i4-mapa.jpg) --audio $(id a4-mapa.mp3) --duration 7 --prompt "$FALA The background must stay a plain uniform chroma-key green screen, waist-up framing, nothing else in the background.");;
  v5-gavea)    args=(--image $(id i5-gavea.jpg) --audio $(id a5-gavea.mp3) --duration 3 --prompt "$FALA");;
  c1-drone)    args=(--start-image $(id c1-drone.jpg) --duration 5 --generate_audio false --prompt "Slow cinematic drone shot descending and gliding toward the Maracanã stadium at night, red lights glowing, city lights twinkling, cars moving on the avenues, smooth motion. Keep the exact look of the image, realistic, no text.");;
  c2-festa)    args=(--start-image $(id c2-festa.jpg) --duration 5 --generate_audio false --prompt "Fans in the stands jump and cheer with arms raised, golden confetti falls through the air, red smoke drifts, flags wave, stadium lights flicker, slight camera push in. Keep the exact look of the image, realistic, no players on the pitch in focus, no text, no logos.");;
  c3-torcida)  args=(--start-image $(id c3-torcida.jpg) --duration 5 --generate_audio false --prompt "The fans in front of the bus sing, jump and wave red and black scarves, red flare smoke drifts, festive night atmosphere, slight handheld camera movement. Keep the exact look of the image and the bus logo unchanged, realistic, no text.");;
esac
higgsfield generate create wan3_0 "${args[@]}" --resolution 1080p --aspect_ratio 9:16 --wait --wait-timeout 30m > log-$n.txt 2>&1
u=$(grep -oE 'https://[^ ]+\.mp4' log-$n.txt | head -1)
[ -n "$u" ] && curl -s -o $n.mp4 "$u" && echo "$n ok" || echo "$n FALHOU: $(tail -2 log-$n.txt)"
