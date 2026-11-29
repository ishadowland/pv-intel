#!/usr/bin/env python3
"""麒麟漏洞库（CVE）索引基线 —— 抓取 / 增量更新 / 渲染

用途：维护 src/security-intel/kylinCveReleaseIndex-2026.md 里的
      「按发布日期 × 8 个发布批次」统计表。新批次上线后跑一次 --update 即可增补。

数据源（前端 Vue SPA 的后端接口，**无需登录、无需 cookie**）：

  列表  POST https://support.kylinos.cn/protalweb/security/cve/list
        {"row":N,"page":P,"query":"","productId":"","arch":"",
         "timeStart":"","timeEnd":"","update_time_start":"","update_time_end":"",
         "sortord":"public_date","sortOrder":"desc"}
  详情  POST https://support.kylinos.cn/protalweb/security/cve/info
        {"allTitle":"<漏洞编号>"}     # 注意是驼峰 allTitle，全小写会返回 Field required

基线文件：data/kylin-cve-index.json（入库，增量合并）

用法:
  python3 scripts/kylin_cve_index.py --init      # 重建基线（覆盖，会丢增量）
  python3 scripts/kylin_cve_index.py --update    # 增量：抓新批次并合并（默认动作）
  python3 scripts/kylin_cve_index.py --render    # 只按基线重渲染 markdown
  python3 scripts/kylin_cve_index.py --update --dry-run   # 只看会新增什么，不落盘
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(REPO, "data", "kylin-cve-index.json")
DOC_FILE = os.path.join(REPO, "src", "security-intel", "kylinCveReleaseIndex-2026.md")

LIST_URL = "https://support.kylinos.cn/protalweb/security/cve/list"
INFO_URL = "https://support.kylinos.cn/protalweb/security/cve/info"
SOURCE_PAGE = "https://support.kylinos.cn/#/security/cve"

PAGE_SIZE = 200
MAX_PAGES = 20
KERNEL_RE = re.compile(r"内核|kernel", re.I)
SEV_CN = {"Critical": "严重", "Important": "高", "Moderate": "中", "Low": "低"}
SEV_ORDER = ["Critical", "Important", "Moderate", "Low"]


def post(url, body, timeout=30):
    data = json.dumps(body).encode()
    req = urllib.request.Request(
        url, data=data, method="POST",
        headers={"Content-Type": "application/json", "Referer": "https://support.kylinos.cn/"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def fetch_page(page, row=PAGE_SIZE):
    body = {
        "row": row, "page": page, "query": "", "productId": "", "arch": "",
        "timeStart": "", "timeEnd": "", "update_time_start": "", "update_time_end": "",
        "sortord": "public_date", "sortOrder": "desc",
    }
    j = post(LIST_URL, body)
    obj = j.get("obj") or {}
    return obj.get("data") or [], obj.get("numFound")


def fetch_detail(title):
    try:
        j = post(INFO_URL, {"allTitle": title})
        return j.get("obj") or {}
    except Exception:
        return {}


def key_of(row):
    """条目的稳定标识：优先 CVE，其次 KVE"""
    ids = row.get("cve_id_info") or {}
    return (ids.get("cve") or ids.get("kve") or row.get("all_title") or "").strip()


def norm_row(row, detail=None):
    ids = row.get("cve_id_info") or {}
    desc = row.get("cve_detail") or ""
    comps = []
    if detail:
        for c in detail.get("product_component_list") or []:
            comps.append({
                "component": c.get("component_name"),
                "product": (c.get("product_info") or {}).get("product_nick_name"),
                "arch": c.get("framework"),
                "fix_version": c.get("version") or "",
                "release_date": (c.get("release_date") or "")[:10],
                "update_date": (c.get("update_date") or "")[:10],
            })
    cvss = []
    if detail:
        for c in detail.get("cvss_info_list") or []:
            cvss.append({"provider": c.get("provider"), "score": c.get("score"), "vector": c.get("value")})
    return {
        "id": key_of(row),
        "title": row.get("all_title"),
        "severity": row.get("threat_severity"),
        "publish_date": (row.get("cve_publicdate") or "")[:10],
        "publish_ts": row.get("cve_publicdate"),
        "update_date": (row.get("cve_updatedate") or "")[:10],
        "cve": ids.get("cve") or "",
        "kve": ids.get("kve") or "",
        "cnnvd": ids.get("cnnvd") or "",
        "cnvd": ids.get("cnvd") or "",
        "detail": desc,
        "is_kernel": bool(KERNEL_RE.search(desc)),
        "components": sorted({c["component"] for c in comps if c.get("component")}),
        "cvss": cvss,
        "affected": comps,
    }


def load_base():
    if not os.path.exists(DATA_FILE):
        return {"source_page": SOURCE_PAGE, "list_api": LIST_URL, "info_api": INFO_URL,
                "baseline_at": None, "total_reported": None, "rows": {}}
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)


def save_base(base):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    base["updated_at"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    raw = json.dumps(base, ensure_ascii=False, indent=1, sort_keys=True)
    base["baseline_sha256"] = hashlib.sha256(raw.encode()).hexdigest()
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        f.write(json.dumps(base, ensure_ascii=False, indent=1, sort_keys=True) + "\n")


def cmd_init(args):
    base = {"source_page": SOURCE_PAGE, "list_api": LIST_URL, "info_api": INFO_URL,
            "baseline_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "total_reported": None, "rows": {}}
    total = 0
    for p in range(1, MAX_PAGES + 1):
        rows, total = fetch_page(p)
        if not rows:
            break
        base["total_reported"] = total
        print(f"  page {p}: {len(rows)} 条", file=sys.stderr)
        for r in rows:
            k = key_of(r)
            if not k:
                continue
            detail = fetch_detail(r["all_title"]) if args.detail else {}
            base["rows"][k] = norm_row(r, detail)
        if len(base["rows"]) >= args.min_rows:
            break
    save_base(base)
    print(f"✅ 基线重建：{len(base['rows'])} 条 / 站点总数 {base['total_reported']}")
    render(base)


def cmd_update(args):
    base = load_base()
    known = set(base.get("rows", {}))
    if not known:
        print("⚠️ 无基线，先跑 --init", file=sys.stderr)
        return cmd_init(args)
    added = 0
    dup = 0
    total = base.get("total_reported")
    for p in range(1, MAX_PAGES + 1):
        rows, total = fetch_page(p)
        if not rows:
            break
        stop = False
        for r in rows:
            k = key_of(r)
            if not k:
                continue
            if k in known:
                dup += 1
                stop = True
                continue
            detail = fetch_detail(r["all_title"]) if args.detail else {}
            base["rows"][k] = norm_row(r, detail)
            known.add(k)
            added += 1
        if stop:
            break
    base["total_reported"] = total
    print(f"新增 {added} 条，已存在 {dup} 条，基线累计 {len(base['rows'])} 条")
    if added and not args.dry_run:
        save_base(base)
        render(base)
    elif args.dry_run:
        print("（dry-run，未落盘）")


def group_by_date(base):
    g = {}
    for r in base["rows"].values():
        g.setdefault(r["publish_date"] or "未知", []).append(r)
    return g


def render(base):
    g = group_by_date(base)
    dates = sorted(g, reverse=True)
    lines = []
    lines.append("| 发布日期 | 条数 | 内核相关 | 严重 | 高 | 中 | 低 | 本批内核条目 |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---|")
    for d in dates:
        v = g[d]
        sev = {s: sum(1 for x in v if x["severity"] == s) for s in SEV_ORDER}
        kern = sorted([x for x in v if x["is_kernel"]], key=lambda x: x["id"])
        ks = "<br>".join(f"`{x['id']}`" for x in kern[:6]) or "—"
        if len(kern) > 6:
            ks += f"<br>…(共{len(kern)})"
        lines.append(
            f"| **{d}** | {len(v)} | {len(kern)} | {sev['Critical']} | {sev['Important']} | "
            f"{sev['Moderate']} | {sev['Low']} | {ks} |"
        )
    table = "\n".join(lines)

    # 内核条目明细
    krows = []
    for d in dates:
        for r in sorted([x for x in g[d] if x["is_kernel"]], key=lambda x: x["id"]):
            score = ""
            for c in r.get("cvss") or []:
                score += f"{c.get('provider')} {c.get('score')} / "
            score = score.strip(" /")
            krows.append(
                f"| {d} | `{r['id']}` | {SEV_CN.get(r['severity'], r['severity'] or '')} | "
                f"{score or '—'} | {r.get('kve') or '—'} | {r.get('cnnvd') or '—'} | "
                f"{', '.join(r.get('components') or []) or '—'} |"
            )
    ktable = "\n".join(
        ["| 发布日期 | 漏洞编号 | 风险 | CVSS | KVE | CNNVD | 组件 |", "|---|---|---|---|---|---|---|"] + krows
    )

    # 明细区（增量区标记）
    doc = DOC_FILE
    with open(doc, encoding="utf-8") as f:
        txt = f.read()
    begin = "<!-- AUTOGEN:TABLE:BEGIN -->"
    end = "<!-- AUTOGEN:TABLE:END -->"
    kbegin = "<!-- AUTOGEN:KERNEL:BEGIN -->"
    kend = "<!-- AUTOGEN:KERNEL:END -->"
    if begin in txt and end in txt:
        pre = txt.split(begin)[0]
        post = txt.split(end)[1]
        txt = pre + begin + "\n" + table + "\n" + end + post
    else:
        txt = txt.rstrip() + "\n\n" + begin + "\n" + table + "\n" + end + "\n"
    if kbegin in txt and kend in txt:
        pre = txt.split(kbegin)[0]
        post = txt.split(kend)[1]
        txt = pre + kbegin + "\n" + ktable + "\n" + kend + post
    else:
        txt = txt.rstrip() + "\n\n" + kbegin + "\n" + ktable + "\n" + kend + "\n"
    with open(doc, "w", encoding="utf-8") as f:
        f.write(txt)
    print(f"✅ 已渲染 {os.path.relpath(doc, REPO)}（{len(dates)} 个批次 / {len(base['rows'])} 条）")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--init", action="store_true", help="重建基线")
    ap.add_argument("--update", action="store_true", help="增量合并新批次")
    ap.add_argument("--render", action="store_true", help="仅渲染 markdown")
    ap.add_argument("--detail", action="store_true", help="同时拉详情(CVSS/受影响产品)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--min-rows", type=int, default=500)
    args = ap.parse_args()
    if args.init:
        cmd_init(args)
    elif args.render:
        render(load_base())
    else:
        cmd_update(args)


if __name__ == "__main__":
    main()
