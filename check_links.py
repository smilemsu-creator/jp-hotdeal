"""브랜드 공식 링크 점검 (Actions에서 수동 실행)"""
import json
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

def check(b):
    req = urllib.request.Request(b["url"], headers={"User-Agent": "Mozilla/5.0 (compatible; jp-hotdeal link check)"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return b, r.status, r.url
    except urllib.error.HTTPError as e:
        return b, e.code, ""
    except Exception as e:
        return b, "실패", str(e)[:70]

with ThreadPoolExecutor(8) as p:
    for b, s, u in p.map(check, json.load(open("site/brands.json", encoding="utf-8"))):
        host = b["url"].split("/")[2].removeprefix("www.")
        if s != 200 or host not in u:
            print("[링크]", b["ko"], b["url"], s, u)
