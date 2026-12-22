"""Fetch public source pages for fact verification. Sites that refuse automated access are logged, not bypassed."""
import requests,re,html,sys,json,pathlib,concurrent.futures as cf
D=pathlib.Path(__file__).resolve().parents[2]/'data/raw/sources'; D.mkdir(exist_ok=True,parents=True)
def go(kv):
    k,u=kv
    try:
        r=requests.get(u,timeout=90,headers={'User-Agent':'Mozilla/5.0 (compatible; research fact-check)'})
        if r.status_code!=200 or 'Just a moment' in r.text[:500]: return k,u,f'BLOCKED {r.status_code}'
        if r.content[:4]==b'%PDF':
            import fitz; t='\n'.join(p.get_text() for p in fitz.open(stream=r.content))
        else:
            t=re.sub(r'<(script|style)\b.*?</\1>',' ',r.text,flags=re.S|re.I); t=html.unescape(re.sub(r'<[^>]+>',' ',t))
        t=re.sub(r'\s+',' ',t); (D/f'{k}.txt').write_text(t,encoding='utf8'); return k,u,f'OK {len(t.split())} words'
    except Exception as e: return k,u,'ERROR '+type(e).__name__
U=json.load(open(D/'urls.json'))
new={k:u for k,u in U.items() if not(D/f'{k}.txt').exists()}
lg=D/'fetch_log.json'; log=json.load(open(lg)) if lg.exists() else {}
with cf.ThreadPoolExecutor(10) as ex:
    for k,u,s in ex.map(go,new.items()): log[k]=[u,s]; print(k,s)
json.dump(log,open(lg,'w'),indent=1)
