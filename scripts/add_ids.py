# Add player IDs to data/sessions.json without a full rebuild: DB.uid[user index] = user_id ('' for guests),
# DB.cid = GA client ids (user_pseudo_id), S.ci[session] = index into DB.cid. Session order = sessions_final.pkl order.
import json, gzip, sys, pandas as pd
site=sys.argv[1] if len(sys.argv)>1 else 'data/'
S=pd.read_pickle('work/sessions_final.pkl')
d=json.load(open(site+'sessions.json'))
users=list(S.user.unique());uidx={u:i for i,u in enumerate(users)}
assert [uidx[u] for u in S.user]==d['S']['u'], 'session order mismatch'
d['uid']=['' if u.startswith('g:') else u for u in users]
up=[k.split('|')[0] for k in S.index]
cids=list(dict.fromkeys(up));cidx={c:i for i,c in enumerate(cids)}
d['cid']=cids;d['S']['ci']=[cidx[c] for c in up]
js=json.dumps(d,ensure_ascii=False,separators=(',',':'))
open(site+'sessions.json','w').write(js)
gzip.open(site+'sessions.json.gz','wb',compresslevel=9).write(js.encode('utf-8'))
print('users',len(users),'with id',sum(1 for u in d['uid'] if u),'client ids',len(cids),'bytes',len(js.encode()))
