import os,json,time,urllib.request as u,urllib.parse as p,urllib.error
T=os.environ['IG_ACCESS_TOKEN'].strip(); I=os.environ['IG_USER_ID'].strip()
import glob
os.makedirs('post',exist_ok=True)
Q=sorted(glob.glob('queue/*.json'),key=os.path.getmtime)
if not Q:
    open('post/status.txt','w').write('queue empty, nothing posted\n'); raise SystemExit(0)
R=json.load(open(Q[0]))
B='https://graph.facebook.com/v23.0/'
log=[]
def save():
    open('post/status.txt','w').write('\n'.join(log).replace(T,'***')+'\n')
def call(url,data=None,headers=None):
    h={'Authorization':'OAuth '+T}; h.update(headers or {})
    try:
        with u.urlopen(u.Request(url,data=data,headers=h),timeout=300) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        log.append(f'ERROR {e.code} {e.read().decode(errors="replace")[:600]}'); save(); raise SystemExit(1)
done='post/posted-'+os.path.basename(R['video'])+'.txt'
if os.path.exists(done): os.remove(Q[0]); log.append('ALREADY POSTED'); save(); raise SystemExit(0)
log.append('account: '+call(B+I+'?fields=username').get('username','?')); save()
cap=open(R['caption'],encoding='utf-8').read()
url='https://raw.githubusercontent.com/'+os.environ['GITHUB_REPOSITORY']+'/'+os.environ['GITHUB_SHA']+'/'+R['video']
c=call(B+I+'/media',p.urlencode({'media_type':'REELS','video_url':url,'caption':cap,'share_to_feed':'true'}).encode())
log.append('container from link'); save()
for _ in range(60):
    time.sleep(5)
    s=call(B+c['id']+'?fields=status_code,status')
    if s.get('status_code')!='IN_PROGRESS': break
    time.sleep(10)
if s.get('status_code')!='FINISHED': log.append('NOT POSTED '+json.dumps(s)); save(); raise SystemExit(1)
m=call(B+I+'/media_publish',p.urlencode({'creation_id':c['id']}).encode())
open(done,'w').write(m['id']); os.remove(Q[0])
log.append('PUBLISHED '+call(B+m['id']+'?fields=permalink').get('permalink',m['id'])); save()
