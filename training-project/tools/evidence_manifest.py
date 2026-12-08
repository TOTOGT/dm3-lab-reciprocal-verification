#!/usr/bin/env python3
"""Deterministic recursive evidence manifest.  build DIR MANIFEST [--exclude GLOB]... ; verify DIR MANIFEST [--exclude GLOB]...
Manifest lines: sha256<TAB>size<TAB>relative/path  (sorted by path, '/' separators). The manifest file itself is always excluded.
Exit 0 ok; 1 verification failed (modified/missing/unexpected); 2 usage/refused (symlink, unreadable)."""
import hashlib, os, sys, fnmatch
def walk(root,excl,skip):
    out=[]
    for d,dirs,files in os.walk(root,followlinks=False):
        dirs.sort()
        for n in sorted(files+[x for x in dirs if os.path.islink(os.path.join(d,x))]):
            p=os.path.join(d,n)
            if os.path.abspath(p)==skip: continue
            rel=os.path.relpath(p,root).replace(os.sep,"/")
            if any(fnmatch.fnmatch(rel,g) for g in excl): continue
            if os.path.islink(p): raise ValueError("symlink refused: "+rel)
            if os.path.isfile(p): out.append(rel)
    return sorted(out)
def digest(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for b in iter(lambda:f.read(1<<20),b""): h.update(b)
    return h.hexdigest()
def build(root,manifest,excl=()):
    skip=os.path.abspath(manifest)
    lines=["%s\t%d\t%s"%(digest(os.path.join(root,r)),os.path.getsize(os.path.join(root,r)),r) for r in walk(root,excl,skip)]
    open(manifest,"w").write("\n".join(lines)+("\n" if lines else "")); return len(lines)
def verify(root,manifest,excl=()):
    want={}
    for ln in open(manifest).read().splitlines():
        h,sz,rel=ln.split("\t",2); want[rel]=(h,int(sz))
    have=walk(root,excl,os.path.abspath(manifest)); errs=[]
    for r in sorted(want):
        p=os.path.join(root,r)
        if not os.path.isfile(p): errs.append("MISSING "+r)
        elif digest(p)!=want[r][0]: errs.append("MODIFIED "+r)
    for r in have:
        if r not in want: errs.append("UNEXPECTED "+r)
    return errs
def main(a):
    if len(a)<3 or a[0] not in("build","verify"): print(__doc__); return 2
    excl=[a[i+1] for i,x in enumerate(a) if x=="--exclude" and i+1<len(a)]
    try:
        if a[0]=="build": print("manifest entries:",build(a[1],a[2],excl)); return 0
        errs=verify(a[1],a[2],excl)
    except (ValueError,OSError) as e: print("REFUSED:",e); return 2
    for e in errs: print(e)
    print("VERIFY",("FAIL" if errs else "OK")); return 1 if errs else 0
if __name__=="__main__": sys.exit(main(sys.argv[1:]))
