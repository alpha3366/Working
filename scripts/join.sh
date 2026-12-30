set -e
mkdir -p work reels queue && openssl enc -d -aes-256-cbc -pbkdf2 -pass env:ENGINE_KEY -in bundle/project.enc | tar xzf - -C work
read NAME MODE FRAMES <<<"$(python3 -c "import json;d=json.load(open('jobs/render.json'));print(d['name'],d['mode'],d['frames'])")"
for f in parts/*.mp4; do echo "file '$PWD/$f'"; done > list.txt
OUT=reels/$NAME.mp4; [ $MODE = test ] && OUT=reels/$NAME-test.mp4
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i work/data/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 22 -maxrate 8M -bufsize 16M -g 60 -flags +cgop -pix_fmt yuv420p -r 30 -c:a aac -b:a 128k -ar 48000 -ac 2 -movflags +faststart -shortest $OUT
ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $OUT | xargs echo "frames made, wanted $FRAMES:"
if [ $MODE = queue ]; then echo "{\"video\":\"$OUT\",\"caption\":\"reels/$NAME.txt\"}" > queue/$NAME.json; fi
git config user.name github-actions; git config user.email github-actions@users.noreply.github.com
git add reels queue; git commit -qm "render $NAME"; git pull -q --rebase; git push -q
