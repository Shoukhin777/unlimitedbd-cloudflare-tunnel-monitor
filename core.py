# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=2**64-1):
    if isinstance(x,str) and re.fullmatch(r"[0-9]{1,20}",x):x=int(x)
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import http.client,ssl,os,base64
from urllib.parse import urlsplit,urlencode
def get(url,path,authorization=None):
    p=urlsplit(url)
    if not isinstance(url,str) or len(url)>1000 or any(ord(c)<=32 or ord(c)==127 for c in url) or "\\" in url or p.scheme!="https" or not p.hostname or p.username is not None or p.password is not None or p.path not in ("","/") or p.query or p.fragment:raise ValueError("HTTPS root origin required")
    headers={"Accept":"application/json","Accept-Encoding":"identity","Connection":"close"}
    if authorization:
        if len(authorization)>8192 or not authorization.isascii() or any(ord(c)<32 or ord(c)==127 for c in authorization):raise ValueError("invalid authorization")
        headers["Authorization"]=authorization
    c=http.client.HTTPSConnection(p.hostname,p.port or 443,timeout=10,context=ssl.create_default_context())
    try:
        c.request("GET",path,headers=headers);r=c.getresponse()
        if r.status!=200 or r.getheader("Content-Encoding","identity").lower()!="identity":raise ValueError("request refused")
        b=r.read(2097153)
        if len(b)>2097152:raise ValueError("response limit")
        return json.loads(b.decode("utf-8"))
    finally:c.close()
def router_auth():
    u=os.environ.get("ROUTEROS_USER");p=os.environ.get("ROUTEROS_PASSWORD")
    if not u or p is None or ":" in u or len(u)+len(p)>4096:raise ValueError("read-only credentials required")
    return "Basic "+base64.b64encode((u+":"+p).encode()).decode()
def run(d):
    x=d["fixture"]
    if not isinstance(x,dict) or x.get("success") is not True or not isinstance(x.get("result"),dict):raise ValueError("API failure")
    r=x["result"];s=r.get("status");deleted=r.get("deleted_at") is not None
    if s not in ("healthy","degraded","down","inactive"):s="unknown"
    return {"status":s,"deleted":deleted,"tunnel_ready":s=="healthy" and not deleted,"origin_verified":False}
def live(d):
    a=d["account_id"];t=d["tunnel_id"];token=os.environ.get("CLOUDFLARE_API_TOKEN")
    if not isinstance(a,str) or not re.fullmatch(r"[a-f0-9]{32}",a) or not isinstance(t,str) or not re.fullmatch(r"[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}",t) or not token:raise ValueError("explicit read-only token and identifiers required")
    return run({"fixture":get("https://api.cloudflare.com","/client/v4/accounts/"+a+"/cfd_tunnel/"+t,"Bearer "+token)})
