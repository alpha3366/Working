import os,json,base64,wave,time,urllib.request as u,urllib.error
L=json.load(open('voice/request.json',encoding='utf-8'))
keys=[(n,os.environ.get(n,'').strip()) for n in ('GEMINI_API_KEY','GEMINI_API_KEY_2','GEMINI_API_KEY_3') if os.environ.get(n,'').strip()]
os.makedirs('voice/lines',exist_ok=True); log=[]
def make(i,l):
    for attempt in range(4):
        for model in ('gemini-3.8-flash-tts','gemini-3.8-flash-lite-tts'):
            for k in range(len(keys)):
                name,key=keys[(i+k)%len(keys)]
                body={'contents':[{'role':'user','parts':[{'text':l['text'],'speechMetadata':{'style':l['style']}}]}],
                      'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':l['voice']}}}}}
                req=u.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',data=json.dumps(body).encode(),headers={'x-goog-api-key':key,'Content-Type':'application/json'})
                try:
                    with u.urlopen(req,timeout=120) as r: d=json.load(r)
                    a=base64.b64decode(d['candidates'][0]['content']['parts'][0]['inlineData']['data'])
                    f=f'voice/lines/{i:02d}.wav'
                    if a[:4]==b'RIFF': open(f,'wb').write(a)
                    else:
                        with wave.open(f,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(a)
                    log.append(f'OK line {i} {name} {model}'); return True
                except urllib.error.HTTPError as e: log.append(f'FAIL line {i} {name} {model} {e.code}')
                except Exception as e: log.append(f'FAIL line {i} {name} {model} {type(e).__name__}')
        time.sleep(65)
    return False
ok=all([make(i,l) for i,l in enumerate(L)])
open('voice/status.txt','w').write('\n'.join(log)+'\n')
raise SystemExit(0 if ok else 1)
