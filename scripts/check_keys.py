import os,urllib.request as u,urllib.error
out=[]
for n in ('GEMINI_API_KEY','GEMINI_API_KEY_2','GEMINI_API_KEY_3'):
    try:
        u.urlopen(u.Request('https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash-tts',headers={'x-goog-api-key':os.environ.get(n,'')}),timeout=30); out.append(n+' OK')
    except urllib.error.HTTPError as e: out.append(n+' FAIL '+str(e.code))
open('voice/keys.txt','w').write(chr(10).join(out)+chr(10))
