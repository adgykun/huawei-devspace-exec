import json
import os

raw = os.environ.get("HW_COOKIES_JSON", "")
print("=== cookie 诊断 ===")
print("原始长度:", len(raw))
print("GitHub Secret 上限: 8192 字符")
print("是否超限:", len(raw) > 8192)

try:
    d = json.loads(raw)
    print("JSON 可解析: True")
    print("项数:", len(d))
    keys = list(d.keys())
    for k in ["cbc-sid", "hlp_token", "SessionID", "hd-csrf", "csrf-eco", "koocdp_sid"]:
        print(f"  {k}:", "存在" if k in d else "缺失")
    print("前 3 项:", keys[:3])
    print("后 3 项:", keys[-3:])
    # 检查值是否有内容
    for k in keys:
        v = d[k]
        if v == "" or v is None:
            print(f"  ⚠️ 空值: {k}")
except Exception as e:
    print("JSON 可解析: False")
    print("解析失败:", type(e).__name__, str(e)[:200])
    print("前 80 字符:", repr(raw[:80]))
    print("后 80 字符:", repr(raw[-80:]))
