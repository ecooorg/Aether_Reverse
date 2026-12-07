"""Optional public-web retrieval through Jina Search/Reader."""
import os
from urllib.parse import quote
from urllib.request import Request, urlopen


def web_search(query, max_chars=6000):
    enabled=os.getenv("ENABLE_WEB_SEARCH","false").strip().casefold() in {"1","true","yes","on"}
    if not enabled or not query.strip():
        return {"status":"disabled" if not enabled else "skipped","content":""}
    base=os.getenv("JINA_SEARCH_BASE_URL","https://s.jina.ai").strip().rstrip("/")
    request=Request(base+"/"+quote(query[:500],safe=""),headers={"Accept":"text/plain","User-Agent":"Aether-Research/1.0"},method="GET")
    try:
        with urlopen(request,timeout=12) as response:
            body=response.read(max_chars+1).decode("utf-8","replace")
        return {"status":"completed","content":body[:max_chars]}
    except Exception as exc:
        return {"status":"unavailable","content":"","error":type(exc).__name__}


def read_web_url(url, max_chars=6000):
    if not (url.startswith("https://") or url.startswith("http://")):
        return {"status":"rejected","content":""}
    base=os.getenv("JINA_READER_BASE_URL","https://r.jina.ai").strip().rstrip("/")
    request=Request(base+"/"+url,headers={"Accept":"text/plain","User-Agent":"Aether-Research/1.0"})
    try:
        with urlopen(request,timeout=12) as response:
            body=response.read(max_chars+1).decode("utf-8","replace")
        return {"status":"completed","content":body[:max_chars]}
    except Exception as exc:
        return {"status":"unavailable","content":"","error":type(exc).__name__}
