cd /home/claude/chhe; export CHROME=/home/claude/chr WORKERS=1; S=$(date +%s); last=0
TOTAL=$(python3 -c "import json;print(round(json.load(open('data/cues.json'))['shots'][-1]['t1']*30))")
for ((f=121; f<TOTAL; f+=40)); do
  o=renders/chunks/$(printf %05d $f).mp4; [ -f $o ] && continue
  now=$(date +%s); [ $((now-S+last)) -gt 280 ] && break
  e=$((f+40)); [ $e -gt $TOTAL ] && e=$TOTAL
  node engine/capture.mjs clip $(python3 -c "print($f/30,$e/30)") renders/part.mp4 >/dev/null && mv renders/part.mp4 $o || break
  last=$(( $(date +%s)-now )); echo "frames $f-$e of $TOTAL ${last}s"
done
