import os,json,urllib.request as u,urllib.error,datetime
T=os.environ['IG_ACCESS_TOKEN'].strip(); I=os.environ['IG_USER_ID'].strip(); B='https://graph.facebook.com/v23.0/'
def get(p):
    try:
        with u.urlopen(u.Request(B+p,headers={'Authorization':'OAuth '+T}),timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e: return {'error':e.read().decode(errors='replace')[:300].replace(T,'***')}
out={'at':datetime.datetime.utcnow().isoformat(),'account':get(I+'?fields=username,followers_count,media_count'),'media':[]}
m=get(I+'/media?fields=id,caption,timestamp,permalink,like_count,comments_count,media_product_type&limit=10')
if 'error' in m: out['error']=m['error']
for x in m.get('data',[]):
    x['caption']=(x.get('caption') or '')[:60]
    for k in ('views','reach','saved','shares','total_interactions','ig_reels_avg_watch_time','ig_reels_video_view_total_time','reels_skip_rate'):
        r=get(x['id']+'/insights?metric='+k)
        x[k]=r['data'][0]['values'][0]['value'] if r.get('data') else r.get('error','')[:160]
    x['comments']=[c.get('text','')[:150] for c in get(x['id']+'/comments?limit=20').get('data',[])]
    out['media'].append(x)
json.dump(out,open('insights/latest.json','w'),ensure_ascii=False,indent=1)
