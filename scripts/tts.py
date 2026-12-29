import os,hashlib,shutil,json,base64,wave,urllib.request as u,urllib.error
text=open('voice/request.txt',encoding='utf-8').read().strip()
keys=[(n,os.environ.get(n,'').strip()) for n in ('GEMINI_API_KEY','GEMINI_API_KEY_2','GEMINI_API_KEY_3')]
log=[];done=False
STYLE='slow, hushed, tense Hindi horror storyteller';VOICE='Charon'
os.makedirs('voice/cache',exist_ok=True)
cache='voice/cache/'+hashlib.sha256(f'{VOICE}|{STYLE}|{text}'.encode()).hexdigest()[:20]+'.wav'
if os.path.exists(cache):
    shutil.copy(cache,'voice/voice.wav')
    open('voice/status.txt','w').write('CACHED no Gemini request used\n')
    raise SystemExit(0)
for name,key in keys:
    if not key: continue
    for model in ('gemini-3.8-flash-tts','gemini-3.8-flash-lite-tts'):
        body={'contents':[{'role':'user','parts':[{'text':text,'speechMetadata':{'style':STYLE}}]}],
              'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':VOICE}}}}}
        req=u.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',data=json.dumps(body).encode(),headers={'x-goog-api-key':key,'Content-Type':'application/json'})
        try:
            with u.urlopen(req,timeout=180) as r: d=json.load(r)
            part=d['candidates'][0]['content']['parts'][0]['inlineData']
            audio=base64.b64decode(part['data'])
            if audio[:4]==b'RIFF': open('voice/voice.wav','wb').write(audio)
            else:
                with wave.open('voice/voice.wav','wb') as w:
                    w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(audio)
            log.append(f'OK {name} {model} {part.get("mimeType")}');done=True;shutil.copy('voice/voice.wav',cache);break
        except urllib.error.HTTPError as e:
            log.append(f'FAIL {name} {model} {e.code} {e.read().decode(errors="replace")[:300]}')
        except Exception as e:
            log.append(f'FAIL {name} {model} {type(e).__name__}')
    if done: break
out='\n'.join(log) or 'no key found'
for _,k in keys:
    if k: out=out.replace(k,'***')
open('voice/status.txt','w').write(out+'\n')
raise SystemExit(0 if done else 1)
