#!/bin/zsh
# Depois da Higgsfield: copia os vídeos, mede onde a fala começa em cada um, transcreve o som deles (tempo por palavra)
# e roda o alinhar_boca.py (vídeo da boca no ritmo da voz limpa). Uso: ./preparar_boca.sh <pasta-gerar> <idioma>
set -e
GER=$1; LANG_=$2; AQUI=${0:A:h}; cd $AQUI
mkdir -p assets/video
for i in 1 2 3 4 5 6 7; do cp $GER/v$i.mp4 assets/video/; done
uv run --quiet --with numpy python - <<'PY' > dados/atraso.txt
import subprocess, numpy as np
def env(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    a=np.frombuffer(r,dtype=np.int16).astype(float); n=80; a=a[:len(a)//n*n].reshape(-1,n); return np.sqrt((a**2).mean(1))
for i in range(1,8):
    v=env(f'assets/video/v{i}.mp4'); a=env(f'assets/audio/l{i}.mp3'); m=min(len(v),len(a),120)
    k=max(range(0,50),key=lambda k: np.dot(a[:m-50], v[k:k+m-50]))
    print(i, round(k*0.01,2))
PY
cat dados/atraso.txt
S=$(mktemp -d)
for i in 1 2 3 4 5 6 7; do
  of=$(awk -v i=$i '$1==i{print $2}' dados/atraso.txt)
  ffmpeg -v error -y -ss $of -i assets/video/v$i.mp4 -vn -ac 1 -ar 44100 $S/ia$i.wav
  ffmpeg -v error -y -f lavfi -i color=black:s=160x120 -i $S/ia$i.wav -shortest -c:v libx264 -c:a aac $S/ia$i.mp4
  (cd ~/.local/share/editonny/engine && uv run --quiet python helpers/transcribe.py $S/ia$i.mp4 --edit-dir $S/t$i --language $LANG_ >/dev/null 2>&1)
done
python3 - $S <<'PY'
import json, glob, sys
S=sys.argv[1]; out=[]
for i in range(1,8):
    w=json.load(open(glob.glob(f'{S}/t{i}/transcripts/*.json')[0]))['words']
    out.append([{'t':x['text'].strip(),'s':round(x['start'],3),'e':round(x['end'],3)} for x in w])
    print(i, ' '.join(x['t'] for x in out[-1]))
json.dump(out, open('dados/palavras-higgsfield.json','w'), ensure_ascii=False)
PY
for i in 1 2 3 4 5 6 7; do python3 alinhar_boca.py $i $(awk -v i=$i '$1==i{print $2}' dados/atraso.txt); done
rm -rf $S
