#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""饕哥技能同步器（master → 各项目副本）

用法：
  python3 10_工具脚本/sync_skills.py report                # 全量漂移报告，不改文件
  python3 10_工具脚本/sync_skills.py report --pkg taoge-reading-hub taoge-system-hub
  python3 10_工具脚本/sync_skills.py apply  --pkg taoge-reading-hub            # 单向覆盖 target
  python3 10_工具脚本/sync_skills.py apply  --pkg taoge-reading-hub --target vault

口径：
  1) 唯一事实源是 .user_skills/ 下的包；其他项目里的同名包一律视为副本，只读比对、按需覆盖。
  2) 包级判据 = 目录内全部文件（相对路径 + sha256）集合是否一致，不看 mtime。
  3) 只处理 target 里已存在的同名包；缺失的包要显式 --install 才会新建（防止副项目被塞满）。
  4) 不删除 target 内多余文件，只在报告里列出（extra），由人决定。
"""
import argparse
import hashlib
import os
import shutil
import sys

MASTER = "/Users/tanghaitao/Library/Application Support/DoubaoWork/Default/.doubaowork/agent_mode/workspace/.user_skills"

TARGETS = {
    "vault": "/Users/tanghaitao/DoubaoWork/taoge-skill-vault_2026-11-25/skills",
    "workbuddy": "/Users/tanghaitao/WorkBuddy/2026-10-28-16-35-40/cognitive-revolution/skills",
}

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".DS_Store"}


def walking(root):
    out = {}
    for base, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if f in (".DS_Store",):
                continue
            p = os.path.join(base, f)
            rel = os.path.relpath(p, root)
            h = hashlib.sha256(open(p, "rb").read()).hexdigest()[:12]
            out[rel] = h
    return out


def packages(root):
    if not os.path.isdir(root):
        return []
    return sorted(
        d for d in os.listdir(root)
        if os.path.isdir(os.path.join(root, d))
        and not d.startswith((".", "_"))
    )


def compare(master_pkg, target_pkg):
    a, b = walking(master_pkg), walking(target_pkg)
    same = [k for k in a if k in b and a[k] == b[k]]
    diff = [k for k in a if k in b and a[k] != b[k]]
    missing = [k for k in a if k not in b]
    extra = [k for k in b if k not in a]
    return same, diff, missing, extra


def report(targets, pkgs):
    rows = []
    for tname in targets:
        root = TARGETS[tname]
        for pkg in pkgs:
            tp = os.path.join(root, pkg)
            if not os.path.isdir(tp):
                rows.append((tname, pkg, "absent", 0, 0, 0, 0))
                continue
            same, diff, missing, extra = compare(os.path.join(MASTER, pkg), tp)
            state = "same" if not (diff or missing) else "drift"
            rows.append((tname, pkg, state, len(same), len(diff), len(missing), len(extra)))
    w = max(len(r[1]) for r in rows) + 2
    print(f"{'target':<10}{'pkg':<{w}}{'state':<8}{'same':>5}{'diff':>6}{'miss':>6}{'extra':>6}")
    for r in rows:
        print(f"{r[0]:<10}{r[1]:<{w}}{r[2]:<8}{r[3]:>5}{r[4]:>6}{r[5]:>6}{r[6]:>6}")
    drift = sum(1 for r in rows if r[2] == "drift")
    absent = sum(1 for r in rows if r[2] == "absent")
    print(f"\n合计 {len(rows)} 组：一致 {len(rows)-drift-absent}｜漂移 {drift}｜缺包 {absent}")
    return rows


def apply(targets, pkgs, install=False):
    done = []
    for tname in targets:
        root = TARGETS[tname]
        for pkg in pkgs:
            src = os.path.join(MASTER, pkg)
            dst = os.path.join(root, pkg)
            if not os.path.isdir(src):
                print(f"跳过（源不存在）：{pkg}")
                continue
            if not os.path.isdir(dst):
                if not install:
                    print(f"跳过（target 无此包，加 --install 才新建）：{tname}/{pkg}")
                    continue
                os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copytree(src, dst, dirs_exist_ok=True)
            same, diff, missing, extra = compare(src, dst)
            ok = not (diff or missing)
            print(f"{'OK ' if ok else 'ERR'} {tname}/{pkg}  同 {len(same)}｜异 {len(diff)}｜缺 {len(missing)}｜多 {len(extra)}")
            if ok:
                done.append(f"{tname}/{pkg}")
    print(f"\n落地 {len(done)} 个副本")
    return done


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["report", "apply"])
    ap.add_argument("--pkg", nargs="*", default=None)
    ap.add_argument("--target", nargs="*", default=list(TARGETS), choices=list(TARGETS))
    ap.add_argument("--install", action="store_true")
    a = ap.parse_args()

    if not os.path.isdir(MASTER):
        sys.exit(f"master 不存在：{MASTER}")
    pkgs = a.pkg if a.pkg else packages(MASTER)
    if a.action == "report":
        report(a.target, pkgs)
    else:
        apply(a.target, pkgs, a.install)


if __name__ == "__main__":
    main()
