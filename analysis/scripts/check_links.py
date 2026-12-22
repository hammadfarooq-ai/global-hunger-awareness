"""Checks that every source address answers. A 401/403/405/429 means the site blocks scripts, not that the link is dead."""
import requests, warnings; from concurrent.futures import ThreadPoolExecutor; from registry import SRC
def g(k):
    try: r = requests.get(SRC[k]['url'], timeout=15, stream=True, headers={'User-Agent': 'Mozilla/5.0'}); c = r.status_code; r.close(); return k, c
    except Exception as e: return k, type(e).__name__
if __name__ == '__main__':
    R = list(ThreadPoolExecutor(12).map(g, SRC)); print(sum(c == 200 for _, c in R), 'of', len(R), 'answered 200'); [print(k, c, SRC[k]['url']) for k, c in R if c != 200]
