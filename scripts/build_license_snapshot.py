#!/usr/bin/env python3
"""產生許可證快照 snapshots/in_licenses.json.gz（2026-11-12 建，本站查核機制；比照 TwTxGNN snapshots/tfda_licenses.json.gz）。

為什麼要有這支：
  藥物頁概覽表的狀態列與張數列、許可證表是程式依證據包（data/bundles，放在 Release）與事實層
  （.claude/cache/license_facts，dump_license_facts 依證據包算）產生或同步的。gate（scripts/check_seo_docs.py）要在沒有
  data/ 的環境也能驗證頁面上的號碼屬於本藥、狀態列與張數列跟事實一致，所以把驗證要用的部分存成快照放進 git。

內容（鍵＝藥物頁檔名去 .md）：
  facts：事實層那一筆（market_status、total、valid、cancelled、partial、licenses{號碼: 狀態} …）
  own：本藥證據包 tfda.records 的號碼（正規化：check_drug_page 的 mv2.norm_id）
  rows／show：程式許可證表（scripts/sync_license_tables.py program_rows，2026-11-24 起）：程式算出的表格列（證據包全部紀錄，最多 20 列）
             與表下的程式文字（來源句、部分紀錄說明；沒有紀錄時只有 NONE_LINE）
  meta：產生日、Release tag、規則所在檔案

什麼時候跑：證據包或事實層變了之後（每週許可證排程與依成分重建都會在改頁後自動跑，並把 snapshots/ 跟 docs/ 一起 commit）。
用法（repo 根目錄，先還原 data/ 並在工作目錄跑 dump_license_facts）：
  python3 scripts/build_license_snapshot.py --ws <工作目錄> [--release-tag data-YYYYMMDD-HHMMSS] [--no-rewrite]
  寫完快照會依新快照跑 scripts/sync_license_tables.py（重排程式許可證表）與 scripts/rewrite_license_counts.py（正文張數）；
  不給 --ws 時不重建快照，只跑這兩支（2026-11-24）。
"""
import datetime as dt
import gzip
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "InTxGNN"
OUT = ROOT / "snapshots" / "in_licenses.json.gz"


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def bundle_for(page):
    for key in (page.stem, page.stem.replace("-", "_"), page.stem.replace("_", "-")):
        f = ROOT / "data/bundles" / key / "drug_bundle.json"
        if f.exists():
            return key, json.loads(f.read_text(encoding="utf-8"))
    return None, None


# 2026-12-25：在地事實表（scripts/build_local_facts_table.py）要用的分布也存進快照的 drugs[<頁>].local，
# 這樣建表與 gate 都不需要 data/。要數哪些欄、怎麼算「現行」都在那支薄殼。
BLFT = _load("in_blft", ROOT / "scripts" / "build_local_facts_table.py")


def build(ws, tag=""):
    p = Path(ws) / ".claude/cache/license_facts" / f"{SITE}.json"
    if not p.exists():
        sys.exit(f"找不到事實層 {p}（先跑 dump_license_facts）")
    fs = json.loads(p.read_text(encoding="utf-8"))
    ck = _load("ck", ROOT / "tools/txgnn/.claude/check_drug_page.py")
    slt = ROOT / "scripts" / "sync_license_tables.py"
    S = _load("slt", slt) if slt.exists() else None
    drugs = {}
    for page in sorted((ROOT / "docs/_drugs").glob("*.md")):
        head = page.read_text(encoding="utf-8", errors="replace")[:3000]
        if "layout: id_redirect" in head or 'http-equiv="refresh"' in head:
            continue
        key, b = bundle_for(page)
        if b is None:
            continue
        tf = b.get("tfda") or {}
        fc = fs.get(key) or fs.get(page.stem) or fs.get(page.stem.replace("-", "_"))
        own = sorted({ck.mv2.norm_id(str(r.get("license_id") or "")) for r in tf.get("records") or []
                      if str(r.get("license_id") or "").strip()} |
                     {ck.mv2.norm_id(k) for k in ((fc or {}).get("licenses") or {})})
        e = {"bundle": key, "facts": fc, "own": own, "local": BLFT.local(tf.get("records") or [])}
        if S is not None and hasattr(S, "program_rows"):
            e["rows"], e["show"] = S.program_rows(tf, fc)
        drugs[page.stem] = e
    meta = {"built": dt.date.today().isoformat(), "release_tag": tag, "pages": len(drugs),
            "rule": "事實層：tools/txgnn/.claude/dump_license_facts_20261021.py；號碼正規化：check_drug_page mv2.norm_id"}
    OUT.parent.mkdir(exist_ok=True)
    raw = json.dumps({"meta": meta, "drugs": drugs}, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    with gzip.GzipFile(OUT, "wb", mtime=0) as fh:
        fh.write(raw)
    print(f"許可證快照：{len(drugs)} 頁 → {OUT.relative_to(ROOT)}（{OUT.stat().st_size // 1024} KB）")


if __name__ == "__main__":
    # 2026-11-19：說明頁／證據等級頁的資料檔跟著重算（scripts/local_facts.py；--check 時不跑）
    import atexit as _lf_ax, os as _lf_os, subprocess as _lf_sp, sys as _lf_sys
    _lf_here = _lf_os.path.dirname(_lf_os.path.abspath(__file__))  # 先算好：atexit 時 __main__ 的 __file__ 已不在（NameError，2026-11-19 修）
    _lf_fail = []  # 2026-11-20：結尾自動重算的回傳值以前被丟掉，失敗不會被發現；現在失敗會印 ✗ 並讓整支 exit 1
    def _lf_chk(r, what):
        if r.returncode:
            print(f"  ✗ 結尾自動重算失敗：{what}（exit {r.returncode}）", file=_lf_sys.stderr)
            _lf_fail.append(what)
        return r
    _lf_ax.register(lambda: _lf_fail and (_lf_sys.stdout.flush(), _lf_os._exit(1)))  # 最先註冊＝最後執行
    _lf_ax.register(lambda: "--check" in _lf_sys.argv or _lf_chk(_lf_sp.run([_lf_sys.executable, _lf_os.path.join(_lf_here, "local_facts.py"), "--write"]), "local_facts.py --write"))
    # 2026-11-19：藥物頁 description 句尾依許可證快照事實層重算（tools/txgnn/.claude/drug_meta_description.py；--check 時不跑）
    _dl_root = _lf_os.path.dirname(_lf_os.path.dirname(_lf_os.path.abspath(__file__)))
    _dl_p = _lf_os.path.join(_dl_root, "tools", "txgnn", ".claude", "drug_meta_description.py")
    _lf_ax.register(lambda: "--check" in _lf_sys.argv or not _lf_os.path.exists(_dl_p) or _lf_chk(_lf_sp.run([_lf_sys.executable, _dl_p, "--apply", "--root", _dl_root]), "drug_meta_description.py --apply"))
    a = sys.argv[1:]
    tag = a[a.index("--release-tag") + 1] if "--release-tag" in a else ""
    if not re.fullmatch(r"(data-[\w-]+)?", tag):
        sys.exit("--release-tag 要是 data-… 的 tag")
    if "--ws" in a:
        build(a[a.index("--ws") + 1], tag)
    else:  # 2026-11-24：不給 --ws（沒有事實層）時不重建快照，只依現有快照重排程式表、改寫正文張數
        print("沒有 --ws：不重建快照，只依現有快照重排程式許可證表、改寫正文張數")
    # 2026-11-24（用戶決定「程式產生許可證表」「正文張數自動改寫」）：快照換了，市場段落的程式許可證表與正文許可證張數
    # 跟著依新快照改寫（--no-rewrite 不跑）。母目錄每週排程在 checker 前就會跑這支，改到的正文行只能是張數句。
    if "--no-rewrite" not in a:
        import subprocess
        # 2026-12-25：快照的 local 區塊一變，在地事實表要跟著重算（之後由排程的 apply_drug_reviews.py 套回頁面）
        for _s, _args in (("sync_license_tables.py", []), ("rewrite_license_counts.py", []),
                          ("build_local_facts_table.py", ["--refresh"])):
            _r = subprocess.run([sys.executable, str(ROOT / "scripts" / _s)] + _args)
            if _r.returncode:
                print(f"  ✗ scripts/{_s} 失敗（exit {_r.returncode}）", file=sys.stderr)
                sys.exit(1)
