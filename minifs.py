#!/usr/bin/env python3
"""ros-fs-probe — 최소 filesystem 엔진 (Law 검증용, 제품 아님).
fix_level 0~5 = 시간축 fix 단계. 각 레벨이 한 추상층의 dominant failure를 제거."""
import os, json
class MiniFS:
    def __init__(self, path, fix_level=0):
        self.path=path; self.fix_level=fix_level
        self.files={}; self.log=[]; self.logf=path+".log"; self.snapf=path+".snap"
    def _op(self,op,*a):
        self.log.append([op,*a])
        with open(self.logf,"a") as f: f.write(json.dumps([op,*a])+"\n")
    def _norm(self,p): return os.path.normpath(p) if self.fix_level>=5 else p
    def create(self,p): p=self._norm(p); self._op("create",p); self.files[p]=""
    def write(self,p,c): p=self._norm(p); self._op("write",p,c); self.files[p]=c
    def rename(self,a,b): a=self._norm(a); b=self._norm(b); self._op("rename",a,b); self.files[b]=self.files.pop(a,"")
    def delete(self,p): p=self._norm(p); self._op("delete",p); self.files.pop(p,None)
    def snapshot(self):
        with open(self.snapf,"w") as f: json.dump({"files":self.files,"log_len":len(self.log)},f)
    def restore(self):
        self.files={}; self.log=[]; snap_len=0
        if os.path.exists(self.snapf):
            s=json.load(open(self.snapf)); self.files=dict(s["files"]); snap_len=s.get("log_len",0)
        if os.path.exists(self.logf):
            lines=open(self.logf).readlines()
            if self.fix_level>=3: lines=lines[snap_len:]      # L3: snapshot 경계 적용
            for ln in lines:
                try: rec=json.loads(ln)
                except Exception:
                    if self.fix_level>=2: continue            # L2: 손상 라인 격리
                    else: raise                               # L0/1: abort
                self.log.append(rec); op=rec[0]
                if op=="create": self.files[rec[1]]=""
                elif op=="write": self.files[rec[1]]=rec[2]
                elif op=="rename": self.files[rec[2]]=self.files.pop(rec[1],"")
                elif op=="delete": self.files.pop(rec[1],None)
    def retention(self, keep=None, safe=True):
        if self.fix_level>=4:                                  # L4: 정책 정의
            if safe: self.snapshot()                           # 경계 정합: snapshot 먼저
            open(self.logf,"w").write(""); self.log=[]         # 그 다음 log truncate
    def health(self):
        if self.fix_level>=1:                                  # L1: 실제 검증
            if not os.path.exists(self.logf):
                return {"files":len(self.files),"status":"UNKNOWN","reason":"log missing(durability unknown)"}
        return {"files":len(self.files),"status":"ok"}
