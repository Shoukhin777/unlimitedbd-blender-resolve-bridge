# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def integer(x,lo=0,hi=10**9):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("integer outside bounds")
    return x
def text(x,n=200):
    if not isinstance(x,str) or not x.strip() or len(x)>n or any(ord(c)<32 for c in x):raise ValueError("invalid text")
    return x
def rows(x,n=256):
    if not isinstance(x,list) or len(x)>n:raise ValueError("invalid array")
    return x
def resolve_app():
    import DaVinciResolveScript as sdk
    app=sdk.scriptapp("Resolve")
    if not app:raise RuntimeError("Resolve scripting unavailable")
    return app
def current_project(app):
    pm=app.GetProjectManager()
    p=pm.GetCurrentProject() if pm else None
    if not p:raise RuntimeError("no project")
    return p
import hashlib,stat
def run(d):
    project=text(d["project"],100);prefix=ident(d["prefix"]);ext=d["extension"]
    if ext not in ("png","exr"):raise ValueError("unsupported sequence format")
    a=integer(d["first"],0,999999);b=integer(d["last"],a,min(a+999,999999));entries=rows(d["frames"],1000)
    if len(entries)!=b-a+1:raise ValueError("incomplete manifest")
    out=[]
    for i,x in zip(range(a,b+1),entries):
        sha=x["sha256"];size=integer(x["bytes"],1,1024**3)
        if integer(x["index"],0,999999)!=i or not isinstance(sha,str) or not re.fullmatch(r"[a-f0-9]{64}",sha):raise ValueError("invalid frame record")
        out.append({"index":i,"name":f"{prefix}{i:06}.{ext}","sha256":sha,"bytes":size})
    if sum(x["bytes"] for x in out)>64*1024**3:raise ValueError("sequence limit")
    return {"project":project,"first":a,"last":b,"frames":out}
def verify(d,directory):
    plan=run(d);root=Path(directory).resolve(strict=True)
    if not root.is_dir():raise ValueError("directory required")
    for x in plan["frames"]:
        f=root/x["name"];s=f.lstat()
        if not stat.S_ISREG(s.st_mode) or getattr(s,"st_file_attributes",0)&0x400 or s.st_size!=x["bytes"]:raise ValueError("frame mismatch")
        h=hashlib.sha256();count=0
        with f.open("rb") as stream:
            for b in iter(lambda:stream.read(1048576),b""):
                count+=len(b)
                if count>x["bytes"]:raise ValueError("frame changed")
                h.update(b)
        t=f.lstat()
        if count!=x["bytes"] or h.hexdigest()!=x["sha256"] or t.st_mtime_ns!=s.st_mtime_ns or t.st_size!=s.st_size:raise ValueError("frame integrity mismatch")
    return {"verified":True,"count":len(plan["frames"]),"bytes":sum(x["bytes"] for x in plan["frames"])}
def import_sequence(d,directory,app):
    plan=run(d);verify(d,directory);p=current_project(app)
    if p.GetName()!=plan["project"]:raise ValueError("current scratch project mismatch")
    root=Path(directory).resolve(strict=True);first=root/plan["frames"][0]["name"]
    clips=p.GetMediaPool().ImportMedia([{"FilePath":str(first),"StartIndex":plan["first"],"EndIndex":plan["last"]}])
    if not clips or len(clips)!=1:raise RuntimeError("import result uncertain")
    return {"imported":True,"media_pool_items":len(clips),"frames_verified":len(plan["frames"])}
