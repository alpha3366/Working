import os,json,time,urllib.request as u,urllib.parse as p,urllib.error
T=os.environ['IG_ACCESS_TOKEN'].strip(); I=os.environ['IG_USER_ID'].strip()
R=json.load(open('post/request.json'))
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
if os.path.exists(done): log.append('ALREADY POSTED'); save(); raise SystemExit(0)
log.append('account: '+call(B+I+'?fields=username').get('username','?')); save()
cap=open(R['caption'],encoding='utf-8').read()
c=call(B+I+'/media',p.urlencode({'media_type':'REELS','upload_type':'resumable','caption':cap,'share_to_feed':'true'}).encode())
data=open(R['video'],'rb').read()
call(c.get('uri') or 'https://rupload.facebook.com/ig-api-upload/v23.0/'+c['id'],data,{'offset':'0','file_size':str(len(data)),'Content-Type':'application/octet-stream'})
log.append('uploaded'); save()
for _ in range(60):
    s=call(B+c['id']+'?fields=status_code,status')
    if s.get('status_code')!='IN_PROGRESS': break
    time.sleep(10)
if s.get('status_code')!='FINISHED': log.append('NOT POSTED '+json.dumps(s)); save(); raise SystemExit(1)
m=call(B+I+'/media_publish',p.urlencode({'creation_id':c['id']}).encode())
open(done,'w').write(m['id'])
log.append('PUBLISHED '+call(B+m['id']+'?fields=permalink').get('permalink',m['id'])); save()
