set -e
i=$1; n=20
mkdir -p work out && openssl enc -d -aes-256-cbc -pbkdf2 -pass env:ENGINE_KEY -in bundle/project.enc | tar xzf - -C work
F=$(python3 -c "import json;print(json.load(open('jobs/render.json'))['frames'])")
read a b <<<"$(python3 -c "print($F*$i//$n/30, $F*($i+1)//$n/30)")"
printf '#!/bin/sh\nexec google-chrome --no-sandbox "$@"\n' > chr && chmod +x chr
cd work && mkdir -p renders review
for try in 1 2 3; do CHROME=$PWD/../chr WORKERS=1 node engine/capture.mjs clip $a $b ../out/$(printf %02d $i).mp4 > log.txt 2>&1 && break; [ $try = 3 ] && { echo "::error::$(tail -c 900 log.txt | tr "\n" " ")"; exit 1; }; sleep 10; done
