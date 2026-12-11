import json
import os

raw = os.environ.get("HW_COOKIES_JSON", "")
print("=== cookie 完整性诊断 ===")
print("原始长度:", len(raw))

d = json.loads(raw)
print("类型:", type(d).__name__)

if isinstance(d, list):
    names = [c.get("name") for c in d]
    print("项数:", len(names))

    keys = ["cbc-sid", "hlp_token", "SessionID", "hd-csrf", "csrf-eco",
            "koocdp_sid", "HWWAFSESID"]
    for k in keys:
        print(f"  {k}:", "存在" if k in names else "★ 缺失")

    # 按域名统计
    domains = {}
    for c in d:
        dm = c.get("domain", "?")
        domains[dm] = domains.get(dm, 0) + 1
    print("\n域名分布:")
    for dm, n in domains.items():
        print(f"  {dm}: {n} 项")

    # workspace 子域的 cookie
    ws = [c.get("name") for c in d if "workspace" in (c.get("domain") or "")]
    print(f"\nworkspace 子域 cookie: {len(ws)} 项")
    if ws:
        print("  ", ws)
    else:
        print("  ★ 完全没有 workspace 子域 cookie！")

    print("\n全部 name:")
    print("  ", names)
else:
    print("不是列表，键:", list(d.keys())[:20])
