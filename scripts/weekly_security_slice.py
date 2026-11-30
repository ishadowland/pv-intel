#!/usr/bin/env python3
"""从周报抽取「网络安全切片」

按需求：周报单独出一份网络安全相关的切片，只提取与
网络安全 / 护网 / 安全漏洞 / 黑客攻击等相关的情报，与其他输出物一起输出。

设计原则（与 meta/pipeline.md「周报不新增事实」一致）：
  · 切片**只重排**周报已有内容，不引入周报之外的新事实
  · 抽取分三块：
      A 安全趋势节  —— 周报「📈 趋势 → 🛡️ 安全」整节原文照搬
      B 情报条目    —— 周报「🧺 评审预筛」里命中安全关键词的行（通过 + 退回）
      C 未闭环安全项 —— 周报「⚠️ 上周未闭环」里命中安全关键词的结构化行（bullet / 表格行）
  · 散文段落不做逐句判断（机械抽取会误伤），仅保留其所属小节标题作为定位

用法:
  python3 scripts/weekly_security_slice.py --weekly src/briefings/2026-W48-weekly.md
  python3 scripts/weekly_security_slice.py --week 2026-W48        # 自动找文件
  python3 scripts/weekly_security_slice.py --week 2026-W48 --dry-run
"""
import argparse
import datetime
import io
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRIEF_DIR = os.path.join(REPO, "src", "briefings")

# 安全切片关键词（需求原文：网络安全 / 护网 / 安全漏洞 / 黑客攻击 + 同义扩展）
SECURITY_KEYWORDS = [
    # 需求原词
    "网络安全", "护网", "安全漏洞", "黑客攻击",
    # 漏洞与攻击实体
    "漏洞", "CVE", "KEV", "ICSA", "CISA", "NVD", "攻击", "入侵", "黑客",
    "勒索", "投毒", "后门", "RCE", "远程代码执行", "越权", "提权", "认证绕过",
    "攻击者", "渗透", "恶意软件", "僵尸网络", "挖矿", "DDoS", "钓鱼", "供应链攻击",
    "暴露面", "扫描器", "绕过认证", "劫持", "中间人", "挂马", "webshell",
]
# 明确排除：这些词常出现在产业/政策语境，避免误判
EXCLUDE_PATTERNS = [
    r"组件价格", r"机制电价", r"竞价", r"碳足迹", r"绿证", r"回收",
]


def is_security(text):
    t = text or ""
    if any(re.search(p, t) for p in EXCLUDE_PATTERNS):
        # 排除词命中时，仍看安全词强度：安全词出现 ≥2 次则保留
        hits = sum(1 for k in SECURITY_KEYWORDS if k in t)
        return hits >= 2
    return any(k in t for k in SECURITY_KEYWORDS)


def read(path):
    with io.open(path, encoding="utf-8") as f:
        return f.read()


def section(text, start_pat, end_pat=r"\n## "):
    """取某个 ## / ### 小节的内容"""
    m = re.search(start_pat, text)
    if not m:
        return None
    start = m.end()
    m2 = re.search(end_pat, text[start:])
    if not m2:
        return text[start:].rstrip()
    return text[start:start + m2.start()].rstrip()


def extract_trend_security(text):
    """A. 安全趋势节 —— 周报「📈 趋势」下的「🛡️ 安全」小节"""
    trend = section(text, r"##\s*📈\s*趋势")
    if not trend:
        return None
    m = re.search(r"###\s*🛡️\s*安全[^\n]*\n", trend)
    if not m:
        return None
    rest = trend[m.end():]
    m2 = re.search(r"\n###\s", rest)
    body = rest[: m2.start()] if m2 else rest
    head = m.group(0).strip()
    return head + "\n\n" + body.strip()


def extract_table_rows(text, block_re):
    """B. 从评审预筛的表格里抽命中安全关键词的行

    注意：表格与 `### 小节标题` 之间有**空行**，正则必须允许空行，
    否则整块匹配不到（曾导致通过/退回均为 0 条）。
    """
    out = []
    for m in re.finditer(block_re, text):
        blk = m.group(0)
        for ln in blk.splitlines():
            s = ln.strip()
            if not s.startswith("|"):
                continue
            if set(s.replace("|", "").strip()) <= set("-: "):
                continue
            if is_security(s):
                out.append(s)
    return out


# 小节标题 → 其后（允许空行）的表格块
TABLE_BLOCK = r"###\s*%s[^\n]*\n(?:\s*\n)*(?:\|[^\n]*\n)+"


def extract_unclosed(text):
    """C. 未闭环里命中安全关键词的结构化行（bullet / 表格行），按小节分组"""
    blk = section(text, r"##\s*⚠️\s*上周未闭环")
    if not blk:
        return []
    groups = []
    cur = None
    for ln in blk.splitlines():
        s = ln.rstrip()
        st = s.strip()
        if st.startswith("###"):
            cur = {"title": st.lstrip("# ").strip(), "rows": []}
            groups.append(cur)
            continue
        if not st.startswith("-") and not st.startswith("|"):
            continue
        if set(st.replace("|", "").strip()) <= set("-: "):
            continue
        if is_security(st):
            if cur is None:
                cur = {"title": "（未归小节）", "rows": []}
                groups.append(cur)
            cur["rows"].append(st)
    return [g for g in groups if g["rows"]]


def find_weekly(week):
    p = os.path.join(BRIEF_DIR, f"{week}-weekly.md")
    return p if os.path.exists(p) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--weekly", help="周报文件路径")
    ap.add_argument("--week", help="ISO 周，如 2026-W48")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    path = args.weekly or (find_weekly(args.week) if args.week else None)
    if not path or not os.path.exists(path):
        print(f"❌ 找不到周报：{path}", file=__import__("sys").stderr)
        raise SystemExit(2)

    text = read(path)
    week = args.week or re.search(r"(\d{4}-W\d{2})", os.path.basename(path)).group(1)

    trend = extract_trend_security(text)
    passed = extract_table_rows(text, TABLE_BLOCK % "✅\\s*通过")
    rejected = extract_table_rows(text, TABLE_BLOCK % "❌\\s*退回")
    unclosed = extract_unclosed(text)

    L = []
    L.append(f"# PV-Intel 网络安全切片 — {week}")
    L.append("")
    L.append(f"> 网络安全专题切片 · 从周报 `{os.path.basename(path)}` 机械抽取 · "
             f"只保留**网络安全 / 护网 / 安全漏洞 / 黑客攻击**相关条目 · 生成于 "
             f"{datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")
    L.append("")
    L.append("## 📐 切片口径")
    L.append("")
    L.append("| 项 | 说明 |")
    L.append("|---|---|")
    L.append("| 抽取源 | 周报原文，**不新增任何周报之外的事实** |")
    L.append("| 命中规则 | 关键词表（网络安全/护网/安全漏洞/黑客攻击 + 漏洞·攻击·勒索·投毒·后门·RCE·暴露面·扫描器·劫持 等同义扩展） |")
    L.append("| 排除 | 组件价格/机制电价/竞价/碳足迹/绿证/回收 等产业政策语境（安全词 ≥2 次时保留） |")
    L.append("| 保留形态 | 安全趋势节（整节照搬）+ 评审预筛表行 + 未闭环结构化行（bullet/表格行）；散文段落不逐句判断 |")
    L.append("")
    L.append(f"> **本切片条目数**：评审预筛通过 {len(passed)} 条 / 退回 {len(rejected)} 条 / "
             f"未闭环 {sum(len(g['rows']) for g in unclosed)} 条")
    L.append("")

    L.append("---")
    L.append("")
    L.append("## 🛡️ 安全趋势")
    L.append("")
    L.append(trend if trend else "_（周报中未找到安全趋势节）_")
    L.append("")

    L.append("## 🧺 评审预筛（安全相关）")
    L.append("")
    if passed:
        L.append(f"### ✅ 通过 {len(passed)} 条")
        L.append("")
        L.append("| # | 情报 | 预筛结论 | 理由（四关） | 出处 |")
        L.append("|---|---|---|---|---|")
        for r in passed:
            L.append(r)
        L.append("")
    if rejected:
        L.append(f"### ❌ 退回 {len(rejected)} 条")
        L.append("")
        L.append("| # | 情报 | 预筛结论 | 理由（四关） | 出处 |")
        L.append("|---|---|---|---|---|")
        for r in rejected:
            L.append(r)
        L.append("")
    if not passed and not rejected:
        L.append("_（周报评审预筛中无安全相关条目）_")
        L.append("")

    L.append("## ⚠️ 未闭环（安全相关）")
    L.append("")
    if unclosed:
        for g in unclosed:
            L.append(f"### {g['title']}")
            L.append("")
            for r in g["rows"]:
                L.append(r)
            L.append("")
    else:
        L.append("_（未闭环中无安全相关条目）_")
        L.append("")

    L.append("---")
    L.append("")
    L.append(f"📎 完整周报：[`{os.path.basename(path)}`]({os.path.basename(path)}) · "
             f"周报索引见 [briefings/README.md](README.md)")
    L.append("")
    L.append("⚠️ 免责声明：本切片为周报的安全视角抽取物，不构成独立情报；"
             "所有结论以链接指向的原文为准。")

    out = "\n".join(L)
    dest = os.path.join(BRIEF_DIR, f"{week}-weekly-security.md")
    if args.dry_run:
        print(out)
    else:
        io.open(dest, "w", encoding="utf-8").write(out)
        print(f"✅ 切片已生成：{os.path.relpath(dest, REPO)}")
        print(f"   趋势节={'有' if trend else '无'} | 通过 {len(passed)} | 退回 {len(rejected)} | 未闭环 {sum(len(g['rows']) for g in unclosed)}")


if __name__ == "__main__":
    main()
