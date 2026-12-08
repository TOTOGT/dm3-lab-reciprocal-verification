#!/usr/bin/env python3
"""Prerequisite checker (DM3-RV-002). Supported platforms: macOS (arm64/x86_64) and Linux x86_64/arm64 (tested here only on Linux). Windows: not supported.
Usage: python3 -I -S -B tools/prereq_check.py [--lean]   Exit 0 = all REQUIRED present; 1 otherwise. --lean also requires elan and enough disk."""
import sys, shutil, subprocess, platform
def ver(cmd):
    try: r=subprocess.run(cmd,capture_output=True,text=True,timeout=20); return (r.stdout+r.stderr).strip().splitlines()[0] if r.returncode==0 else None
    except Exception: return None
def main(argv):
    lean="--lean" in argv; rows=[]; bad=0
    def add(name,ok,detail,required):
        nonlocal bad; rows.append((name,"OK" if ok else ("MISSING" if required else "absent (optional)"),detail)); bad+= (not ok and required)
    add("platform",platform.system() in("Linux","Darwin"),platform.platform(),True)
    add("python>=3.9",sys.version_info>=(3,9),sys.version.split()[0],True)
    v=ver(["git","--version"]); add("git",v is not None,v or "install git",True)
    v=ver(["node","--version"]); add("node (LG scripts only)",v is not None,v or "needed only for verify.js",False)
    v=ver(["sha256sum","--version"]) or ver(["shasum","--version"]); add("sha256 tool (sha256sum or shasum)",v is not None,v or "",False)
    v=ver(["elan","--version"]); add("elan",v is not None,v or "install: https://github.com/leanprover/elan",lean)
    v=ver(["lean","--version"]); add("lean on PATH",v is not None,v or "elan provides it after a toolchain is installed",lean)
    free=shutil.disk_usage(".").free/2**30; add("free disk >= 10 GB (Lean+Mathlib replay)",free>=10,"%.1f GB free"%free,lean)
    for n,s,d in rows: print("%-42s %-18s %s"%(n,s,d))
    print("PREREQUISITES","FAIL" if bad else "OK"); return 1 if bad else 0
if __name__=="__main__": sys.exit(main(sys.argv[1:]))
