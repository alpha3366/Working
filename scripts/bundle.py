# usage: bundle.py <project_dir> <name> <test|queue>  : encrypt a prepared project and ask GitHub to render it
import sys,os,json,base64,secrets,subprocess,urllib.request as u
from nacl import public
proj,name,mode=sys.argv[1:4]
T=open('/mnt/user-data/uploads/New_Text_Document_1.txt',encoding='utf-8-sig').read().strip()
B='https://api.github.com/repos/alpha3366/Working/actions/secrets'
def call(m,url,b=None):
    r=u.Request(url,method=m,data=json.dumps(b).encode() if b else None,headers={'Authorization':'Bearer '+T})
    with u.urlopen(r,timeout=30) as x: return json.loads(x.read() or b'{}')
key=secrets.token_hex(32)
k=call('GET',B+'/public-key')
enc=public.SealedBox(public.PublicKey(base64.b64decode(k['key']))).encrypt(key.encode())
call('PUT',B+'/ENGINE_KEY',{'encrypted_value':base64.b64encode(enc).decode(),'key_id':k['key_id']})
parts=[p for p in ('engine','data','script.json','people.js','lib.js','shots.js','cast.js') if os.path.exists(f'{proj}/{p}')]
subprocess.run(f"tar czf - -C {proj} {' '.join(parts)} | openssl enc -aes-256-cbc -pbkdf2 -pass env:K -out /tmp/repo/bundle/project.enc",shell=True,check=True,env={**os.environ,'K':key})
frames=round(json.load(open(f'{proj}/data/cues.json'))['shots'][-1]['t1']*30)
json.dump({'name':name,'frames':frames,'mode':mode,'t':secrets.token_hex(4)},open('/tmp/repo/jobs/render.json','w'))
print('bundled',frames,'frames')
